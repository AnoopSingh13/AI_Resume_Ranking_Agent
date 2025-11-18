
import re
from agents.ner_agent import normalize

def analyze_jd(jd_text: str):
    t = normalize(jd_text)
    # heuristic: pick top skills present, weight by frequency
    from collections import Counter
    words = t.split()
    ctr = Counter(words)
    candidate_skills = []
    
    try:
        from agents.ner_agent import SKILLS
    except Exception:
        SKILLS = []
    weights = {}
    for s in SKILLS:
        if s in t:
            w = t.count(s)
            weights[s] = w
    
    if not weights:
        
        common = ctr.most_common(10)
        for i,(w,c) in enumerate(common):
            weights[w] = c
    
    max_w = max(weights.values()) if weights else 1
    for k in list(weights.keys()):
        weights[k] = round(weights[k]/max_w, 3)
    return {"weights": weights, "text": jd_text}
