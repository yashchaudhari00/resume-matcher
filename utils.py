
import re
import PyPDF2
import io
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
from skills import SKILL_HIERARCHY

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


# ── PDF Text Extraction ──────────────────────────────────────────────────────

def extract_text_from_pdf(uploaded_file) -> str:
    text = ""
    try:
        # Read the uploaded file bytes into a BytesIO stream
        pdf_bytes = io.BytesIO(uploaded_file.read())
        reader = PyPDF2.PdfReader(pdf_bytes)

        # Loop through every page and collect text
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    except Exception as e:
        # If extraction fails, return empty string; app handles it gracefully
        print(f"[ERROR] Could not extract text from PDF: {e}")
        return ""

    # Normalize: lowercase + collapse extra whitespace
    return re.sub(r"\s+", " ", text.lower()).strip()


# ── Skill Extraction ─────────────────────────────────────────────────────────

def build_master_skill_list() -> list:
    all_skills = set()
    for parent, children in SKILL_HIERARCHY.items():
        all_skills.add(parent.lower())
        for child in children:
            all_skills.add(child.lower())
    return sorted(all_skills)


def extract_skills_from_text(text: str) -> set:
    text_lower = text.lower()
    master_skills = build_master_skill_list()
    found_skills = set()

    for skill in master_skills:
        # Escape special regex chars (e.g., "c++", ".net")
        escaped = re.escape(skill)
        # Use word boundary so "go" doesn't match inside "golang" accidentally
        pattern = r"(?<!\w)" + escaped + r"(?!\w)"
        if re.search(pattern, text_lower):
            found_skills.add(skill)

    return found_skills


# ── Candidate Name Extraction ────────────────────────────────────────────────

def extract_candidate_name(text: str, filename: str) -> str:
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # First meaningful line is likely the name
    if lines:
        first_line = lines[0].strip()
        # A name is typically short (2–5 words) and has no digits
        words = first_line.split()
        if 1 <= len(words) <= 5 and not re.search(r"\d", first_line):
            # Title-case it for display
            return first_line.title()

    # Fallback: use filename without the .pdf extension
    name = filename.replace(".pdf", "").replace("_", " ").replace("-", " ")
    return name.title()


# ── Hierarchy-Based Skill Matching ───────────────────────────────────────────

def match_skills_with_hierarchy(
    required_skills: set,
    resume_skills: set
) -> tuple:
    matched = {}   # key = required skill, value = "Exact Match" or "Matched via ..."
    missing = set()

    for req_skill in required_skills:
        req_lower = req_skill.lower()

        # ── 1. Exact match ──────────────────────────────────────────────────
        if req_lower in resume_skills:
            matched[req_skill] = "Exact Match"
            continue

        # ── 2. Hierarchy match: req_skill is a PARENT in the hierarchy ──────
        # Check if any of its child skills appear in the resume
        if req_lower in SKILL_HIERARCHY:
            children = [c.lower() for c in SKILL_HIERARCHY[req_lower]]
            found_child = next((c for c in children if c in resume_skills), None)
            if found_child:
                matched[req_skill] = f"Matched via related framework ({found_child})"
                continue

        # ── 3. Hierarchy match: req_skill is a CHILD of some parent ─────────
        # If resume has the parent skill, treat it as a match
        for parent, children in SKILL_HIERARCHY.items():
            children_lower = [c.lower() for c in children]
            if req_lower in children_lower:
                if parent.lower() in resume_skills:
                    matched[req_skill] = f"Matched via parent skill ({parent})"
                    break
        else:
            # None of the hierarchy checks matched
            if req_skill not in matched:
                missing.add(req_skill)

    return matched, missing


# ── Embedding-Based Semantic Similarity ──────────────────────────────────────

def compute_embedding_score(job_description: str, resume_text: str) -> float:
    model = get_model()

    # Generate embeddings (2D arrays required by cosine_similarity)
    jd_embedding = model.encode([job_description])
    resume_embedding = model.encode([resume_text])

    # cosine_similarity returns a 2D matrix; grab the single value
    similarity = cosine_similarity(jd_embedding, resume_embedding)[0][0]

    # Clip to [0, 1] in case of floating-point edge cases, then scale
    similarity = float(np.clip(similarity, 0.0, 1.0))
    return round(similarity * 100, 2)


# ── Rule-Based Score ─────────────────────────────────────────────────────────

def compute_rule_score(matched: dict, required_skills: set) -> float:
    if not required_skills:
        return 0.0
    score = len(matched) / len(required_skills) * 100
    return round(score, 2)


# ── Hybrid Final Score ───────────────────────────────────────────────────────

def compute_final_score(rule_score: float, embedding_score: float) -> float:
   
    if rule_score == 100.0:
        return 100.0
    final = (0.6 * embedding_score) + (0.4 * rule_score)
    return round(final, 2)


# ── Full Candidate Analysis Pipeline ─────────────────────────────────────────

def analyze_candidate(
    uploaded_file,
    job_description: str,
    required_skills: set
) -> dict:
    filename = uploaded_file.name

    # Step 1 – Extract text
    resume_text = extract_text_from_pdf(uploaded_file)

    if not resume_text:
        # Return a default "failed" result if PDF text extraction failed
        return {
            "Candidate Name": filename.replace(".pdf", "").title(),
            "File": filename,
            "Final Score": 0,
            "Rule Score": 0,
            "Embedding Score": 0,
            "Matched Skills": {},
            "Missing Skills": list(required_skills),
            "Status": "Extraction Failed",
        }

    # Step 2 – Candidate name
    candidate_name = extract_candidate_name(resume_text, filename)

    # Step 3 – Extract skills from resume
    resume_skills = extract_skills_from_text(resume_text)

    # Step 4 – Match skills
    matched, missing = match_skills_with_hierarchy(required_skills, resume_skills)

    # Step 5 – Rule score
    rule_score = compute_rule_score(matched, required_skills)

    # Step 6 – Embedding score
    embedding_score = compute_embedding_score(job_description, resume_text)

    # Step 7 – Final hybrid score
    final_score = compute_final_score(rule_score, embedding_score)

    return {
        "Candidate Name": candidate_name,
        "File": filename,
        "Final Score": final_score,
        "Rule Score": rule_score,
        "Embedding Score": embedding_score,
        "Matched Skills": matched,       # dict: {skill: match_type}
        "Missing Skills": list(missing), # list of unmatched required skills
    }
