import json
from docx import Document


def load_candidates(file_path):
    """
    Loads all candidates from a JSONL file.

    Parameters
    ----------
    file_path : str

    Returns
    -------
    list
    """

    candidates = []

    with open(file_path, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            try:
                candidate = json.loads(line)
                candidates.append(candidate)

            except json.JSONDecodeError:
                continue

    print(f"Loaded {len(candidates)} candidates")

    return candidates


def load_job_description(docx_path):
    """
    Reads the entire Job Description from a DOCX file.

    Parameters
    ----------
    docx_path : str

    Returns
    -------
    str
    """

    document = Document(docx_path)

    paragraphs = []

    for para in document.paragraphs:

        text = para.text.strip()

        if text:
            paragraphs.append(text)

    jd_text = "\n".join(paragraphs)

    print("Job Description Loaded")

    return jd_text