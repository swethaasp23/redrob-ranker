AI_SKILLS = {
    "NLP",
    "Fine-tuning LLMs",
    "LoRA",
    "Milvus",
    "Vector Database",
    "Embeddings",
    "Retrieval",
    "Ranking",
    "BentoML",
    "Speech Recognition"
}

SERVICE_COMPANIES = {
    "TCS",
    "Infosys",
    "Wipro",
    "Cognizant",
    "Capgemini",
    "Mindtree",
    "Accenture"
}


def extract_features(candidate):

    score = 0

    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})
    skills = candidate.get("skills", [])

    years = profile.get("years_of_experience", 0)

    if 5 <= years <= 9:
        score += 15

    ai_skill_count = 0

    for skill in skills:
        if skill.get("name") in AI_SKILLS:
            ai_skill_count += 1

    score += ai_skill_count * 4

    current_company = profile.get("current_company", "")

    if current_company not in SERVICE_COMPANIES:
        score += 10
    else:
        score -= 5

    score += signals.get("recruiter_response_rate", 0) * 20

    score += signals.get("interview_completion_rate", 0) * 15

    score += signals.get("github_activity_score", 0) * 0.2

    if signals.get("open_to_work_flag", False):
        score += 5

    if signals.get("willing_to_relocate", False):
        score += 5

    notice = signals.get("notice_period_days", 90)

    if notice <= 30:
        score += 10
    elif notice <= 60:
        score += 5

    return round(score, 4)