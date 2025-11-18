
def generate_summary(name: str, candidate_skills, score, gaps):
    top_skills = ", ".join(candidate_skills[:6]) if candidate_skills else "No extracted skills"
    gap_text = ", ".join(gaps) if gaps else "None"
    summary = f"{name}: Score {score}%. Top skills: {top_skills}. Missing skills: {gap_text}."
    return summary
