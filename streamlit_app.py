import streamlit as st
import tempfile, os, csv
from agents.ingestion_agent import extract_text
from agents.ner_agent import extract_skills
from agents.jd_agent import analyze_jd
from agents.match_agent import compute_final_score, fit_level
from agents.summary_agent import generate_summary
import pandas as pd

st.set_page_config(page_title="Resume Screening Agent", layout="wide")
st.title("AI-Powered Resume Screening & Candidate Ranking (Prototype)")

st.sidebar.header("Upload")
uploaded_jd = st.sidebar.file_uploader("Upload Job Description (txt)", type=["txt"])
uploaded_resumes = st.sidebar.file_uploader("Upload Resumes (txt, pdf, docx)", accept_multiple_files=True)

if st.sidebar.button("Process"):
    if not uploaded_jd:
        st.sidebar.error("Please upload a job description (.txt)")
    else:
        jd_text = uploaded_jd.read().decode('utf-8')
        jd = analyze_jd(jd_text)
        jd_weights = jd["weights"]
        rows = []
        for f in uploaded_resumes:
            # save to temp
            t = tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(f.name)[1])
            t.write(f.read())
            t.close()
            text = extract_text(t.name)
            skills = extract_skills(text)
            score = compute_final_score(skills, text, jd_weights)
            level = fit_level(score)
            missing = [s for s in jd_weights.keys() if s.lower() not in [k.lower() for k in skills]]
            summary = generate_summary(f.name, skills, score, missing)
            rows.append({"name": f.name, "score": score, "fit": level, "skills": ", ".join(skills), "missing": ", ".join(missing), "summary": summary})
        df = pd.DataFrame(rows).sort_values("score", ascending=False)
        st.data_editor(df)
        csv = df.to_csv(index=False)
        st.download_button("Download report.csv", csv, file_name="report.csv")
