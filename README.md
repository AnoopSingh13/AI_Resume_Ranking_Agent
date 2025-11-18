
# AI-Powered Enterprise Resume Screening & Candidate Ranking Agent

**Project**: Resume Screening & Candidate Ranking (Enterprise Agent)  
**Folder**: `/mnt/data/resume_agent`

## What this contains
- A lightweight, ready-to-run prototype of the Resume Screening Agent:
  - `agents/` – small, modular agent scripts (ingestion, NER, JD parser, matcher, summary)
  - `app.py` – command-line pipeline to process resumes and a job description and generate `output/report.csv`
  - `streamlit_app.py` – simple Streamlit UI to upload resumes and a job description and display rankings
  - `data/` – sample resumes and a sample job description
  - `output/` – generated outputs (CSV)
  - `presentation.pptx` or `slides.md` – project PPT or fallback markdown slides
  - `requirements.txt` – Python dependencies
  - `README.md` – this file

## Installation (local)
1. Create a Python 3.9+ virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   > Note: `python-pptx` is optional (used to generate the PPT). If it fails, the project still runs.

## Run CLI pipeline (quick)
```bash
python app.py
```
This will:
- read resumes from `data/resumes/`
- read JD from `data/jds/job1.txt`
- produce `output/report.csv` with scores, fit-level, summary.

## Run Streamlit UI
```bash
streamlit run streamlit_app.py
```
Open the URL shown by Streamlit to upload resumes and a job description.

## Project Structure
```
/mnt/data/resume_agent
├── agents
│   ├── ingestion_agent.py
│   ├── ner_agent.py
│   ├── jd_agent.py
│   ├── match_agent.py
│   └── summary_agent.py
├── app.py
├── streamlit_app.py
├── data
│   ├── resumes
│   │   ├── candidate_A.txt
│   │   ├── candidate_B.txt
│   │   └── candidate_C.txt
│   └── jds
│       └── job1.txt
├── output
│   └── (report.csv generated after run)
├── requirements.txt
└── presentation.pptx  (or slides.md)
```

## Notes & Next steps
- The extraction is intentionally simple and dependency-light (keyword-based NER). To improve:
  - Plug in spaCy or Hugging Face NER models.
  - Replace TF-IDF matching with embedding-based vector search (sentence-transformers + FAISS).
  - Integrate LLM (OpenAI/Endpoint) for richer summaries and JD understanding.
  - Add authentication, database, and a proper frontend for enterprise deployment.

Enjoy! — I created the project files and zipped them; download link below.
