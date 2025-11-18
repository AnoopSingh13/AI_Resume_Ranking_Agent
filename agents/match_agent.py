
from typing import Dict, List
from sklearn.feature_extraction.text import TfidfVectorizer
import math

def skill_match(candidate_skills: List[str], jd_weights: Dict[str, float]) -> float:
    if not jd_weights:
        return 0.0
    matched = 0.0
    total = sum(jd_weights.values()) if jd_weights else 1.0
    for s,w in jd_weights.items():
        if s.lower() in [c.lower() for c in candidate_skills]:
            matched += w
    return (matched/total) if total>0 else 0.0

def experience_match(resume_text: str) -> float:
    # heuristic: look for patterns like 'X years' and take max
    import re
    years = re.findall(r"(\d{1,2})\s+years?", resume_text.lower())
    years = [int(y) for y in years]
    if not years:
        return 0.5  # neutral
    maxy = max(years)
    return min(1.0, maxy/10.0)  # saturate at 10 years

def education_match(resume_text: str) -> float:
    t = resume_text.lower()
    if "ph.d" in t or "phd" in t:
        return 1.0
    if "master" in t or "ms " in t or "m.sc" in t:
        return 0.9
    if "bachelor" in t or "b.sc" in t or "btech" in t or "be " in t:
        return 0.7
    return 0.4

def compute_final_score(candidate_skills, resume_text, jd_weights):
    s_skill = skill_match(candidate_skills, jd_weights)
    s_exp = experience_match(resume_text)
    s_edu = education_match(resume_text)
    # weights (configurable)
    score = (s_skill * 0.50) + (s_exp * 0.30) + (s_edu * 0.10)
    # scale to 0-100
    return round(score * 100, 2)

def fit_level(score: float):
    if score >= 85:
        return "Excellent"
    if score >= 70:
        return "Good"
    if score >= 50:
        return "Average"
    return "Poor"
