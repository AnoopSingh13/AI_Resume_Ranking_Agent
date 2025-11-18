import os, csv
from agents.ingestion_agent import extract_text
from agents.ner_agent import extract_skills
from agents.jd_agent import analyze_jd
from agents.match_agent import compute_final_score, fit_level
from agents.summary_agent import generate_summary

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
RESUME_DIR = os.path.join(DATA_DIR, "resumes")
JD_PATH = os.path.join(DATA_DIR, "jds", "job1.txt")
OUTPUT = os.path.join(os.path.dirname(__file__), "output", "report.csv")

def process_all(resume_dir=RESUME_DIR, jd_path=JD_PATH, out=OUTPUT):
    jd_text = open(jd_path, "r", encoding="utf-8").read()
    jd = analyze_jd(jd_text)
    jd_weights = jd["weights"]
    rows = []
    if not os.path.exists(os.path.dirname(out)):
        os.makedirs(os.path.dirname(out), exist_ok=True)
    for fn in os.listdir(resume_dir):
        path = os.path.join(resume_dir, fn)
        text = extract_text(path)
        skills = extract_skills(text)
        score = compute_final_score(skills, text, jd_weights)
        level = fit_level(score)
        missing = [s for s in jd_weights.keys() if s.lower() not in [k.lower() for k in skills]]
        summary = generate_summary(fn.replace(".txt",""), skills, score, missing)
        rows.append({"name": fn, "score": score, "fit": level, "skills": ";".join(skills), "missing": ";".join(missing), "summary": summary})
    # write CSV
    keys = ["name","score","fit","skills","missing","summary"]
    with open(out, "w", encoding="utf-8", newline='') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print("Wrote report:", out)

if __name__ == "__main__":
    process_all()
