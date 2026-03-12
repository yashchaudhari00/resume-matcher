# 📄 Intelligent Resume Screening and Candidate Matching System

A Python-based NLP application that automatically screens multiple resumes
against a job description, ranks candidates by relevance, and explains
which skills were matched or missing.

---

## 🚀 How to Run

```bash
# 1. Install all dependencies
pip install -r requirements.txt

# 2. Launch the web app
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
resume_matcher/
├── app.py            → Streamlit web application (UI + flow control)
├── utils.py          → Core NLP logic (extraction, matching, scoring)
├── skills.py         → Skill hierarchy dictionary (parent → child skills)
├── requirements.txt  → Python package dependencies
└── README.md         → This file
```

---

## 🧠 How the System Works

### Step 1 — Job Description Input
You paste a job description into the text area. The system scans it for
every known skill keyword from the predefined skill vocabulary.

### Step 2 — Resume Upload
You upload one or more PDF resumes. The system uses `PyPDF2` to extract all
text from each file automatically.

### Step 3 — Skill Extraction (NLP)
Skills are extracted using a combination of:
- **Predefined skill vocabulary** — built from the SKILL_HIERARCHY dictionary
- **Regex word-boundary matching** — ensures "go" doesn't accidentally match
  inside the word "algorithm"
- Works for **any skill** — not hard-coded to a specific domain

### Step 4 — Hierarchy-Based Matching
The `SKILL_HIERARCHY` dictionary in `skills.py` maps parent skills to their
related child skills/frameworks. For example:

```
"python" → ["django", "flask", "fastapi", ...]
"java"   → ["spring boot", "hibernate", "maven", ...]
```

If the job requires **Python** and a resume only mentions **Django**, the
system recognises Django as a related framework of Python and counts it as a
match — without penalising the candidate for using a different keyword.

Output format shows only the **required skill name**, not the child:
```
✔ Python  (Matched via related framework: django)
✘ TensorFlow  (Missing)
```

### Step 5 — Semantic Similarity (Embeddings)
The system uses `sentence-transformers` with the `all-MiniLM-L6-v2` model to:
1. Convert the job description into a dense vector embedding
2. Convert each resume into a dense vector embedding
3. Compute cosine similarity between the two vectors

This catches cases where a resume uses different but semantically equivalent
wording (e.g., "ML pipeline" vs "machine learning workflow").

### Step 6 — Hybrid Scoring

| Condition | Formula |
|-----------|---------|
| All required skills matched (rule_score = 100) | Final Score = 100 |
| Otherwise | Final Score = (0.7 × Embedding Score) + (0.3 × Rule Score) |

This blend rewards both **exact skill presence** and **overall relevance**.

### Step 7 — Ranking & Export
Candidates are sorted by Final Score (highest first). You can:
- View matched/missing skills per candidate
- Set a custom threshold slider to define "Strong Match" vs "Weak Match"
- Download all results as a CSV file

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.9+ | Core language |
| Streamlit | Interactive web UI |
| PyPDF2 | PDF text extraction |
| sentence-transformers | Semantic embeddings |
| scikit-learn | Cosine similarity calculation |
| pandas | Results table + CSV export |
| NumPy | Vector operations |

---

## 💡 Key Design Decisions

- **No hard-coded domains** — the skill list covers 40+ technology categories
  and is easily extended by editing `skills.py`
- **Hierarchy mapping improves recall** — catches framework-level mentions
  even when the parent language/technology isn't explicitly stated
- **Semantic embeddings improve precision** — handles paraphrasing, synonyms,
  and context that keyword matching alone would miss
- **Lazy model loading** — the transformer model is loaded once and reused,
  keeping the app responsive on repeated uploads

---

## ✏️ Extending the Skill Dictionary

To add new skills, open `skills.py` and add entries to `SKILL_HIERARCHY`:

```python
"your new skill": ["related tool 1", "related tool 2", "framework name"],
```

No other code changes are needed — the system picks up new entries automatically.
