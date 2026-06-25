import pandas as pd


def export_csv(top_candidates, output_path):

    rows = []

    rank = 1

    for c in top_candidates:

        reasoning = (
            f"{c['years']} yrs experience; "
            f"{c['ai_skills']} AI skills; "
            f"response rate {c['response_rate']:.2f}; "
            f"notice {c['notice']} days."
        )

        rows.append({
            "candidate_id": c["candidate_id"],
            "rank": rank,
            "score": round(c["score"], 2),
            "reasoning": reasoning
        })

        rank += 1

    pd.DataFrame(rows).to_csv(output_path, index=False)

    print("Saved:", output_path)