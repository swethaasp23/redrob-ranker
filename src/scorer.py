from features import extract_features


def score_candidates(candidates):

    scored = []

    for candidate in candidates:

        score = extract_features(candidate)

        scored.append({
            "candidate_id": candidate["candidate_id"],
            "score": score
        })

    return scored