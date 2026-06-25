from datetime import datetime

# -------------------------
# Skills
# -------------------------

AI_SKILLS = {
    "NLP",
    "Fine-tuning LLMs",
    "LoRA",
    "Milvus",
    "Embeddings",
    "Retrieval",
    "Ranking",
    "Vector Database",
    "BentoML",
    "LLM",
    "RAG",
    "Sentence Transformers",
    "FAISS",
    "Pinecone",
    "Qdrant",
    "Weaviate"
}

VECTOR_DB = {
    "Milvus",
    "Pinecone",
    "Qdrant",
    "FAISS",
    "Weaviate",
    "Elasticsearch",
    "OpenSearch"
}

EVALUATION_SKILLS = {
    "NDCG",
    "MRR",
    "MAP",
    "A/B Testing",
    "AB Testing",
    "Evaluation"
}

SERVICE_COMPANIES = {
    "TCS",
    "Infosys",
    "Wipro",
    "Cognizant",
    "Capgemini",
    "Accenture",
    "Mindtree"
}

GOOD_KEYWORDS = [
    "retrieval",
    "ranking",
    "recommendation",
    "search",
    "matching",
    "embeddings",
    "vector",
    "semantic search",
    "reranking",
    "re-ranking",
    "candidate matching",
    "information retrieval",
    "bm25"
]

BAD_KEYWORDS = [
    "computer vision",
    "image classification",
    "speech recognition",
    "robotics",
    "tts"
]

GOOD_TITLES = [
    "ai engineer",
    "machine learning engineer",
    "ml engineer",
    "data scientist",
    "applied scientist",
    "search engineer",
    "recommendation engineer",
    "nlp engineer"
]

MEDIUM_TITLES = [
    "backend engineer",
    "software engineer",
    "data engineer",
    "analytics engineer"
]

BAD_TITLES = [
    "marketing",
    "sales",
    "operations",
    "hr",
    "recruiter",
    "customer support"
]


def count_keyword_hits(text, keywords):

    text = text.lower()

    count = 0

    for word in keywords:

        if word.lower() in text:
            count += 1

    return count


def extract_features(candidate):

    score = 0

    profile = candidate.get("profile", {})
    skills = candidate.get("skills", [])
    history = candidate.get("career_history", [])
    signals = candidate.get("redrob_signals", {})

    years = profile.get("years_of_experience", 0)

    title = profile.get("current_title", "").lower()

    # -------------------------
    # Experience
    # -------------------------

    if 5 <= years <= 9:
        score += 50
    elif 4 <= years < 5:
        score += 25
    elif years > 12:
        score -= 30
    elif years < 3:
        score -= 30

    # -------------------------
    # Title
    # -------------------------

    if any(t in title for t in GOOD_TITLES):
        score += 30

    elif any(t in title for t in MEDIUM_TITLES):
        score += 10

    elif any(t in title for t in BAD_TITLES):
        score -= 60

    # -------------------------
    # Skill Counts
    # -------------------------

    ai_skill_count = 0
    vector_count = 0
    eval_count = 0
    expert_skills = 0

    for skill in skills:

        name = skill.get("name", "")

        if name in AI_SKILLS:
            ai_skill_count += 1

        if name in VECTOR_DB:
            vector_count += 1

        if name in EVALUATION_SKILLS:
            eval_count += 1

        if skill.get("proficiency", "").lower() == "advanced":
            expert_skills += 1

    score += ai_skill_count * 10
    score += vector_count * 15
    score += eval_count * 20

    # -------------------------
    # Career History
    # -------------------------

    history_text = ""

    service_jobs = 0

    for job in history:

        history_text += " "
        history_text += job.get("title", "")
        history_text += " "
        history_text += job.get("description", "")

        if job.get("company", "") in SERVICE_COMPANIES:
            service_jobs += 1

    good_hits = count_keyword_hits(
        history_text,
        GOOD_KEYWORDS
    )

    bad_hits = count_keyword_hits(
        history_text,
        BAD_KEYWORDS
    )

    score += good_hits * 20
    score -= bad_hits * 20

    # -------------------------
    # Service Company Penalty
    # -------------------------

    if len(history) > 0:

        ratio = service_jobs / len(history)

        if ratio == 1:
            score -= 30

        elif ratio > 0.5:
            score -= 15

    # -------------------------
    # Recruiter Signals
    # -------------------------

    score += signals.get(
        "recruiter_response_rate",
        0
    ) * 30

    score += signals.get(
        "interview_completion_rate",
        0
    ) * 20

    score += signals.get(
        "saved_by_recruiters_30d",
        0
    ) * 2

    score += signals.get(
        "github_activity_score",
        0
    ) * 0.4

    score += signals.get(
        "search_appearance_30d",
        0
    ) * 0.05

    # -------------------------
    # Open To Work
    # -------------------------

    if signals.get(
        "open_to_work_flag",
        False
    ):
        score += 10

    # -------------------------
    # Relocation
    # -------------------------

    if signals.get(
        "willing_to_relocate",
        False
    ):
        score += 8

    # -------------------------
    # Notice Period
    # -------------------------

    notice = signals.get(
        "notice_period_days",
        90
    )

    if notice == 0:
        score += 20

    elif notice <= 30:
        score += 15

    elif notice <= 60:
        score += 8

    elif notice > 90:
        score -= 15

    # -------------------------
    # Last Active
    # -------------------------

    try:

        last = signals.get(
            "last_active_date"
        )

        if last:

            days = (
                datetime.now() -
                datetime.strptime(
                    last,
                    "%Y-%m-%d"
                )
            ).days

            if days <= 30:
                score += 15

            elif days > 180:
                score -= 15

    except:
        pass

    # -------------------------
    # Honeypot Detection
    # -------------------------

    honeypot = False

    if years < 2 and expert_skills >= 8:
        honeypot = True
        score -= 100

    for skill in skills:

        if (
            skill.get("proficiency", "").lower() == "advanced"
            and skill.get("duration_months", 0) == 0
        ):
            honeypot = True
            score -= 40

    return {
        "score": round(score, 2),
        "years": years,
        "ai_skills": ai_skill_count,
        "vector_db": vector_count,
        "evaluation": eval_count,
        "honeypot": honeypot
    }