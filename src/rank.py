from loader import load_candidates, load_job_description
from scorer import score_candidates
from export import export_csv

INPUT_FILE = "data/candidates.jsonl"
JD_FILE = "data/job_description.docx"
OUTPUT_FILE = "data/output.csv"

# Load data
candidates = load_candidates(INPUT_FILE)
jd_text = load_job_description(JD_FILE)

print("Candidates Loaded:", len(candidates))

# Score candidates
scores = score_candidates(candidates, jd_text)

# Sort
scores = sorted(
    scores,
    key=lambda x: x["score"],
    reverse=True
)

top100 = scores[:100]

# Export
export_csv(top100, OUTPUT_FILE)

print("Top 100 generated successfully.")