import re

# A sample skills list -- extend for your domain
SKILLS = [
    "python","machine learning","deep learning","nlp","sql","pandas","numpy","scikit-learn",
    "tensorflow","keras","pytorch","aws","azure","docker","kubernetes","rest api","linux",
    "git","spark","hadoop","java","c++","tableau","power bi","excel","r"
]

def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", text.lower())

def extract_skills(text: str):
    t = normalize(text)
    found = set()
    for s in SKILLS:
        if s.lower() in t:
            found.add(s)
    return sorted(found)
