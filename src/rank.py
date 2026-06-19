from loader import load_candidates
from scorer import score_candidates
from export import export_csv

INPUT_FILE = "data/candidates.jsonl"
OUTPUT_FILE = "data/output.csv"


candidates = load_candidates(INPUT_FILE)

print("Loaded:", len(candidates))

scores = score_candidates(candidates)

scores = sorted(
    scores,
    key=lambda x: x["score"],
    reverse=True
)

top100 = scores[:100]

export_csv(top100, OUTPUT_FILE)

print("Top 100 generated")