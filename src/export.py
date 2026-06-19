import pandas as pd


def export_csv(top_candidates, output_path):

    rows = []

    rank = 1

    for c in top_candidates:

        rows.append({
            "candidate_id": c["candidate_id"],
            "rank": rank,
            "score": c["score"],
            "reasoning": "AI/ML relevance, experience and behavioral signals match JD."
        })

        rank += 1

    df = pd.DataFrame(rows)

    df.to_csv(output_path, index=False)

    print("Saved:", output_path)