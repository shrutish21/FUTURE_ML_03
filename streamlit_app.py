import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import tempfile
import os

from src.preprocessing import clean_text
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity
from src.pdf_reader import extract_text_from_pdf

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="TalentLens AI", layout="wide")

# =========================
# DARK UI
# =========================
st.markdown("""
<style>
body { background-color: #0b0f19; color: #e5e7eb; }
.block-container { padding-top: 2rem; max-width: 1100px; }
.stButton>button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border-radius: 10px;
}
.tag {
    display:inline-block;
    padding:6px 12px;
    margin:4px;
    border-radius:20px;
    background:#1f2937;
    color:#93c5fd;
}
.tag-miss {
    background:#3f1d1d;
    color:#f87171;
}
</style>
""", unsafe_allow_html=True)

st.title("🧠 TalentLens AI")
st.caption("AI Resume Screening System")

# =========================
# MODE SELECT
# =========================
mode = st.radio("Select Mode", ["Candidate Mode", "Recruiter Mode"])

# =========================
# SKILL SCORE FUNCTION
# =========================
def skill_score(job_skills, resume_skills):
    if not job_skills:
        return 0
    
    intersection = len(set(job_skills) & set(resume_skills))
    
    precision = intersection / len(resume_skills) if resume_skills else 0
    recall = intersection / len(job_skills)
    
    return (precision + recall) / 2

# =========================
# GAUGE
# =========================
def show_gauge(score):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score * 100,
        title={'text': "Match Score"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#6366f1"},
            'steps': [
                {'range': [0, 40], 'color': "#7f1d1d"},
                {'range': [40, 70], 'color': "#78350f"},
                {'range': [70, 100], 'color': "#14532d"}
            ],
        }
    ))
    fig.update_layout(height=250)
    return fig

# =========================================================
# 👤 CANDIDATE MODE
# =========================================================
if mode == "Candidate Mode":

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    job_desc = st.text_area("Enter Job Description")

    if st.button("Analyze Resume"):

        if uploaded_file and job_desc.strip():

            with st.spinner("Analyzing resume... ⏳"):

                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    temp_path = tmp.name

                resume_text = extract_text_from_pdf(temp_path)
                os.remove(temp_path)

                if not resume_text:
                    st.error("Could not read PDF ❌")
                    st.stop()

                resume_cleaned = clean_text(resume_text)
                job_cleaned = clean_text(job_desc)

                job_skills = extract_skills(job_cleaned)
                resume_skills = extract_skills(resume_cleaned)

                similarity = compute_similarity([resume_cleaned], job_cleaned)[0]
                skill_score_value = skill_score(job_skills, resume_skills)

                final_score = 0.5 * similarity + 0.5 * skill_score_value
                missing = list(set(job_skills) - set(resume_skills))

            st.markdown("---")

            col1, col2 = st.columns(2)

            with col1:
                st.plotly_chart(show_gauge(final_score), use_container_width=True)

            with col2:
                st.metric("Match", f"{final_score*100:.0f}%")
                st.metric("Similarity", f"{similarity*100:.0f}%")
                st.metric("Skill Match", f"{skill_score_value*100:.0f}%")

            st.progress(final_score)

            # Match quality
            if final_score >= 0.75:
                st.success("Excellent Match 🚀")
            elif final_score >= 0.5:
                st.info("Good Match 👍")
            elif final_score >= 0.3:
                st.warning("Low Match ⚠️")
            else:
                st.error("Very Low Match ❌")

            st.markdown("### ✅ Your Skills")
            for s in resume_skills:
                st.markdown(f'<span class="tag">{s}</span>', unsafe_allow_html=True)

            st.markdown("### ❌ Missing Skills")
            if missing:
                for s in missing:
                    st.markdown(f'<span class="tag tag-miss">{s}</span>', unsafe_allow_html=True)
            else:
                st.success("Perfect Match 🎉")

        else:
            st.warning("Upload resume and enter job description")

# =========================================================
# 👥 RECRUITER MODE
# =========================================================
elif mode == "Recruiter Mode":

    st.header("👥 Recruiter Dashboard")

    uploaded_files = st.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    job_desc_multi = st.text_area("Enter Job Description")

    if st.button("Analyze Candidates"):

        if uploaded_files and job_desc_multi.strip():

            with st.spinner("Analyzing resumes... ⏳"):

                job_cleaned = clean_text(job_desc_multi)
                job_skills = extract_skills(job_cleaned)

                results = []

                for idx, file in enumerate(uploaded_files):

                    try:
                        temp_path = f"temp_{idx}.pdf"

                        with open(temp_path, "wb") as f:
                            f.write(file.getvalue())

                        resume_text = extract_text_from_pdf(temp_path)
                        os.remove(temp_path)

                        if not resume_text:
                            continue

                        resume_cleaned = clean_text(resume_text)
                        resume_skills = extract_skills(resume_cleaned)

                        similarity = compute_similarity([resume_cleaned], job_cleaned)[0]
                        skill_score_value = skill_score(job_skills, resume_skills)

                        final_score = 0.5 * similarity + 0.5 * skill_score_value
                        missing = list(set(job_skills) - set(resume_skills))

                        results.append({
                            "Name": file.name,
                            "Score": round(final_score, 2),
                            "Similarity": round(similarity, 2),
                            "Skill Match": round(skill_score_value, 2),
                            "Missing Skills": ", ".join(missing) if missing else "None"
                        })

                    except Exception as e:
                        st.error(f"Error in {file.name}: {e}")

            if len(results) == 0:
                st.error("No valid resumes processed ❌")
                st.stop()

            df = pd.DataFrame(results).sort_values(by="Score", ascending=False)

            st.subheader("🏆 Candidate Ranking")
            st.dataframe(df, use_container_width=True)

            st.subheader("🔥 Top Candidates")

            for i in range(min(3, len(df))):
                row = df.iloc[i]

                with st.expander(f"{i+1}. {row['Name']} (Score: {row['Score']})"):
                    st.write(f"Similarity: {row['Similarity']}")
                    st.write(f"Skill Match: {row['Skill Match']}")
                    st.write(f"Missing Skills: {row['Missing Skills']}")

        else:
            st.warning("Upload resumes and enter job description")