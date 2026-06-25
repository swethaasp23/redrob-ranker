from features import AI_SKILLS


def generate_reason(candidate, semantic):

    reasons = []

    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})
    skills = candidate.get("skills", [])
    history = candidate.get("career_history", [])

    years = profile.get("years_of_experience", 0)

    # ----------------------------
    # Semantic similarity
    # ----------------------------

    if semantic >= 80:
        reasons.append("Excellent semantic match with the Job Description.")
    elif semantic >= 70:
        reasons.append("Strong semantic alignment with required role.")
    elif semantic >= 60:
        reasons.append("Moderate semantic similarity to the JD.")

    # ----------------------------
    # Experience
    # ----------------------------

    if 5 <= years <= 9:
        reasons.append(
            f"{years:.1f} years of experience matches preferred range."
        )

    # ----------------------------
    # AI Skills
    # ----------------------------

    ai = []

    for skill in skills:

        name = skill.get("name", "")

        if name in AI_SKILLS:
            ai.append(name)

    if ai:

        top = ", ".join(ai[:4])

        reasons.append(
            f"Relevant AI skills: {top}."
        )

    # ----------------------------
    # Career
    # ----------------------------

    history_text = ""

    for job in history:

        history_text += " "
        history_text += job.get("description", "").lower()

    if "retrieval" in history_text:
        reasons.append("Hands-on retrieval system experience.")

    if "ranking" in history_text:
        reasons.append("Worked on ranking pipelines.")

    if "recommendation" in history_text:
        reasons.append("Recommendation system exposure.")

    if "search" in history_text:
        reasons.append("Search system experience.")

    # ----------------------------
    # Recruiter Signals
    # ----------------------------

    if signals.get("open_to_work_flag"):
        reasons.append("Open to work.")

    response = signals.get("recruiter_response_rate", 0)

    if response >= 0.80:
        reasons.append("Excellent recruiter response rate.")

    notice = signals.get("notice_period_days", 90)

    if notice <= 30:
        reasons.append("Short notice period.")

    if signals.get("willing_to_relocate"):
        reasons.append("Willing to relocate.")

    if not reasons:
        reasons.append("Overall profile aligns with JD.")

    return " ".join(reasons)