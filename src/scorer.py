from features import extract_features
from embeddings import (
    get_embedding,
    get_embeddings,
    build_full_candidate_text,
    similarity
)
from reasoning import generate_reason


def score_candidates(candidates, jd_text):

    scored = []

    # Compute JD embedding only once
    jd_embedding = get_embedding(jd_text)
    print("Building candidate texts...")

    candidate_texts = [
    build_full_candidate_text(c)
    for c in candidates
    ]

    print("Generating candidate embeddings...")

    candidate_embeddings = get_embeddings(candidate_texts)

    for index, candidate in enumerate(candidates):

        # -------------------------
        # Feature Score
        # -------------------------

        feature = extract_features(candidate)

        feature_score = feature["score"]
        years = feature["years"]
        ai_count = feature["ai_skills"]

        # -------------------------
        # Semantic Score
        # -------------------------

        candidate_embedding = candidate_embeddings[index]

        semantic_points = similarity(
        candidate_embedding,
        jd_embedding
        )

        semantic = {
        "semantic_score": round(semantic_points, 2),
        "career_similarity": round(semantic_points, 2),
        "summary_similarity": round(semantic_points, 2),
        "skills_similarity": round(semantic_points, 2)
        }

        # -------------------------
        # Recruiter Signals
        # -------------------------

        signals = candidate.get("redrob_signals", {})

        response_rate = signals.get(
            "recruiter_response_rate",
            0
        )

        notice = signals.get(
            "notice_period_days",
            90
        )

        # -------------------------
        # Bonus Logic
        # -------------------------

        bonus = 0

        if 5 <= years <= 8:
            bonus += 20

        if ai_count >= 5:
            bonus += 25
        elif ai_count >= 3:
            bonus += 15

        if response_rate >= 0.80:
            bonus += 15
        elif response_rate >= 0.60:
            bonus += 8

        if notice <= 30:
            bonus += 15
        elif notice <= 60:
            bonus += 8

        # -------------------------
        # Final Score
        # -------------------------

        final_score = (
            feature_score * 0.65 +
            semantic_points * 0.35 +
            bonus
        )

        # -------------------------
        # Reasoning
        # -------------------------

        reasoning = generate_reason(
            candidate,
            semantic_points
        )

        # -------------------------
        # Store Result
        # -------------------------

        scored.append({

            "candidate_id": candidate["candidate_id"],

            "score": round(final_score, 2),

            "reasoning": reasoning,

            "years": years,

            "response_rate": response_rate,

            "notice": notice,

            "ai_skills": ai_count,

            "semantic_score": semantic["semantic_score"],

            "career_similarity": semantic["career_similarity"],

            "summary_similarity": semantic["summary_similarity"],

            "skills_similarity": semantic["skills_similarity"]

        })

    return scored