from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


# -------------------------------------------------
# Load model only once
# -------------------------------------------------

print("Loading Sentence Transformer model...")

MODEL = SentenceTransformer("all-MiniLM-L6-v2")

print("Model Loaded")


# -------------------------------------------------
# Generic embedding function
# -------------------------------------------------

def get_embedding(text):
    """
    Converts text into an embedding vector.

    Parameters
    ----------
    text : str

    Returns
    -------
    numpy.ndarray
    """

    if text is None:
        text = ""

    text = str(text).strip()

    if len(text) == 0:
        text = " "

    embedding = MODEL.encode(
        text,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding

def get_embeddings(texts):
    """
    Generate embeddings for multiple texts in one batch.

    Parameters
    ----------
    texts : list[str]

    Returns
    -------
    numpy.ndarray
    """

    cleaned = []

    for text in texts:

        if text is None:
            text = ""

        text = str(text).strip()

        if len(text) == 0:
            text = " "

        cleaned.append(text)

    embeddings = MODEL.encode(
        cleaned,
        batch_size=64,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings

# -------------------------------------------------
# Cosine similarity
# -------------------------------------------------

def similarity(vec1, vec2):
    """
    Returns cosine similarity (0-100)

    Parameters
    ----------
    vec1
    vec2

    Returns
    -------
    float
    """

    score = cosine_similarity(
        [vec1],
        [vec2]
    )[0][0]

    return float(score * 100)


# -------------------------------------------------
# Candidate text builders
# -------------------------------------------------

def build_summary_text(candidate):

    profile = candidate.get("profile", {})

    parts = [

        profile.get("headline", ""),

        profile.get("summary", ""),

        profile.get("current_title", "")
    ]

    return "\n".join(parts)


def build_skills_text(candidate):

    skills = candidate.get("skills", [])

    skill_names = []

    for skill in skills:

        name = skill.get("name", "")

        if name:

            skill_names.append(name)

    return " ".join(skill_names)


def build_career_text(candidate):

    history = candidate.get("career_history", [])

    texts = []

    for job in history:

        texts.append(job.get("title", ""))

        texts.append(job.get("description", ""))

    return "\n".join(texts)


def build_full_candidate_text(candidate):
    """
    Complete candidate profile
    """

    return "\n".join([
        build_summary_text(candidate),
        build_skills_text(candidate),
        build_career_text(candidate)
    ])


# -------------------------------------------------
# Semantic score
# -------------------------------------------------

def semantic_score(candidate, jd_embedding):
    """
    Computes semantic similarity using ONE embedding.

    Candidate profile:
    - headline
    - summary
    - skills
    - career

    Returns
    -------
    dict
    """

    candidate_text = build_full_candidate_text(candidate)

    candidate_embedding = get_embedding(candidate_text)

    score = similarity(
        candidate_embedding,
        jd_embedding
    )

    return {
        "semantic_score": round(score, 2),
        "career_similarity": round(score, 2),
        "summary_similarity": round(score, 2),
        "skills_similarity": round(score, 2)
    }