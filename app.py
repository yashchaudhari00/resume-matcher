# app.py
# --------------------------------------------------------------
# Main Streamlit application for the Intelligent Resume Screening
# and Candidate Matching System.
#
# How to run:
#   streamlit run app.py
# --------------------------------------------------------------

import streamlit as st
import pandas as pd
from utils import extract_skills_from_text, analyze_candidate

# ── Page Configuration ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="Resume Screening System",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS for a cleaner look ────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1f4e79;
    }
    .sub-title {
        font-size: 1rem;
        color: #555;
        margin-bottom: 1.5rem;
    }
    .score-card {
        background-color: #f0f4ff;
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    .strong-match {
        color: #1a7f37;
        font-weight: bold;
    }
    .weak-match {
        color: #cf6c00;
        font-weight: bold;
    }
    .skill-matched {
        border-radius: 5px;
        padding: 2px 8px;
        margin: 2px;
        display: inline-block;
        font-size: 0.85rem;
    }
    .skill-missing {
        border-radius: 5px;
        padding: 2px 8px;
        margin: 2px;
        display: inline-block;
        font-size: 0.85rem;
    }
    hr {
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)


# ── App Header ───────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">📄 Intelligent Resume Screening System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Automatically match and rank candidates against a job description using NLP.</div>', unsafe_allow_html=True)
st.markdown("---")


# ── Sidebar: Inputs ──────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configuration")

    # Threshold slider – filter candidates below this score
    threshold = st.slider(
        label="Minimum Match Score (%)",
        min_value=0,
        max_value=100,
        value=70,
        step=5,
        help="Candidates with a final score above this are shown as 'Strong Match'."
    )

    st.markdown("---")
    st.markdown("**How scoring works:**")
    st.markdown("- 🟢 Rule Score: % of required skills matched")
    st.markdown("- 🔵 Embedding Score: Semantic similarity")
    st.markdown("- 🏆 Final Score: 60% embedding + 40% rule-based")
    st.markdown("- If all skills matched → Final Score = 100")


# ── Main: Job Description Input ──────────────────────────────────────────────
st.subheader("📋 Step 1 — Enter Job Description")
job_description = st.text_area(
    label="Paste the job description below:",
    height=200,
    placeholder=(
        "Example:\n"
        "We are looking for a Python developer with experience in "
        "Django, REST APIs, PostgreSQL, and Docker. Knowledge of "
        "AWS and CI/CD pipelines is a plus..."
    )
)

# ── Main: Resume Upload ───────────────────────────────────────────────────────
st.subheader("📁 Step 2 — Upload Resume PDFs")
uploaded_files = st.file_uploader(
    label="Upload one or more resume PDF files:",
    type=["pdf"],
    accept_multiple_files=True,
    help="Only PDF files are supported. You can upload multiple files at once."
)

# Show upload count
if uploaded_files:
    st.info(f"✅ {len(uploaded_files)} resume(s) uploaded.")

st.markdown("---")


# ── Main: Process Button ──────────────────────────────────────────────────────
process_clicked = st.button("🚀 Screen Resumes", use_container_width=True, type="primary")

if process_clicked:

    # ── Validation ────────────────────────────────────────────────────────────
    if not job_description.strip():
        st.error("⚠️ Please enter a job description before screening.")
        st.stop()

    if not uploaded_files:
        st.error("⚠️ Please upload at least one resume PDF.")
        st.stop()

    # ── Extract required skills from job description ──────────────────────────
    with st.spinner("🔍 Extracting required skills from job description..."):
        required_skills = extract_skills_from_text(job_description)

    if not required_skills:
        st.warning(
            "⚠️ No known skills were detected in the job description. "
            "The system will still compute semantic scores, but rule-based "
            "matching requires recognized skill keywords."
        )
        required_skills = set()  # Allow process to continue with 0 required skills
    else:
        st.success(f"🎯 **{len(required_skills)} required skill(s) detected:** "
                   f"{', '.join(sorted(required_skills))}")

    st.markdown("---")

    # ── Analyse each resume ───────────────────────────────────────────────────
    results = []
    progress_bar = st.progress(0, text="Analysing resumes...")

    for idx, uploaded_file in enumerate(uploaded_files):
        # Reset file pointer (important if Streamlit has already read it)
        uploaded_file.seek(0)

        with st.spinner(f"Analysing: **{uploaded_file.name}**"):
            result = analyze_candidate(uploaded_file, job_description, required_skills)
            results.append(result)

        # Update progress
        progress = (idx + 1) / len(uploaded_files)
        progress_bar.progress(progress, text=f"Processed {idx + 1} / {len(uploaded_files)} resumes")

    progress_bar.empty()

    # ── Sort candidates by Final Score (descending) ───────────────────────────
    results.sort(key=lambda x: x["Final Score"], reverse=True)

    # ── Results Header ────────────────────────────────────────────────────────
    st.subheader("🏆 Step 3 — Ranked Candidates")
    st.markdown(f"Showing results for **{len(results)}** candidate(s) | "
                f"Threshold set at **{threshold}%**")
    st.markdown("---")

    # ── Display each candidate ────────────────────────────────────────────────
    for rank, result in enumerate(results, start=1):
        final_score  = result["Final Score"]
        rule_score   = result["Rule Score"]
        emb_score    = result["Embedding Score"]
        matched      = result["Matched Skills"]    # dict
        missing      = result["Missing Skills"]    # list
        name         = result["Candidate Name"]
        filename     = result["File"]

        # Determine status based on threshold
        status       = "Strong Match ✅" if final_score >= threshold else "Weak Match ⚠️"
        status_class = "strong-match" if final_score >= threshold else "weak-match"

        # ── Expandable card per candidate ─────────────────────────────────
        with st.expander(
            f"#{rank}  {name}   |   Score: {final_score}%   |   {status}",
            expanded=(rank == 1)   # Auto-expand the top candidate
        ):
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("🏆 Final Score",    f"{final_score}%")
            col2.metric("📐 Rule Score",     f"{rule_score}%")
            col3.metric("🧠 Embedding Score", f"{emb_score}%")
            col4.metric("📄 File",           filename)

            st.markdown(f"**Status:** <span class='{status_class}'>{status}</span>",
                        unsafe_allow_html=True)

            st.markdown("---")

            # ── Matched Skills ─────────────────────────────────────────────
            st.markdown("**✅ Matched Skills:**")
            if matched:
                for skill, match_type in matched.items():
                    st.markdown(
                        f"<span class='skill-matched'>✔ {skill.title()} "
                        f"<i>({match_type})</i></span>",
                        unsafe_allow_html=True
                    )
            else:
                st.markdown("_No required skills matched._")

            st.markdown("<br>", unsafe_allow_html=True)

            # ── Missing Skills ─────────────────────────────────────────────
            st.markdown("**❌ Missing Skills:**")
            if missing:
                for skill in missing:
                    st.markdown(
                        f"<span class='skill-missing'>✘ {skill.title()}</span>",
                        unsafe_allow_html=True
                    )
            else:
                st.markdown("_No missing skills — all requirements covered!_")

    st.markdown("---")

    # ── Download CSV ──────────────────────────────────────────────────────────
    st.subheader("💾 Download Results")

    # Build a flat DataFrame for CSV export
    csv_rows = []
    for result in results:
        matched_str = "; ".join(
            [f"{s} ({t})" for s, t in result["Matched Skills"].items()]
        )
        missing_str = "; ".join(result["Missing Skills"])
        status_label = "Strong Match" if result["Final Score"] >= threshold else "Weak Match"

        csv_rows.append({
            "Candidate Name":  result["Candidate Name"],
            "File":            result["File"],
            "Final Score (%)": result["Final Score"],
            "Rule Score (%)":  result["Rule Score"],
            "Embedding Score (%)": result["Embedding Score"],
            "Matched Skills":  matched_str,
            "Missing Skills":  missing_str,
            "Status":          status_label,
        })

    df = pd.DataFrame(csv_rows)
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Results as CSV",
        data=csv_data,
        file_name="resume_screening_results.csv",
        mime="text/csv",
        use_container_width=True,
    )

    # ── Summary Table ─────────────────────────────────────────────────────────
    st.markdown("### 📊 Summary Table")
    display_df = df[["Candidate Name", "Final Score (%)", "Rule Score (%)",
                      "Embedding Score (%)", "Status"]].copy()
    st.dataframe(display_df, use_container_width=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<center><small>Built with Python · Streamlit · sentence-transformers · scikit-learn</small></center>",
    unsafe_allow_html=True
)
