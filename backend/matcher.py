import re
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = "all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)


COMMON_SKILLS = [
    "python", "java", "c++", "javascript", "html", "css", "react",
    "fastapi", "flask", "django", "sql", "mysql", "postgresql", "mongodb",
    "machine learning", "deep learning", "pytorch", "tensorflow", "keras",
    "opencv", "computer vision", "nlp", "transformer", "llm", "embeddings",
    "data analysis", "pandas", "numpy", "scikit-learn", "statistics",
    "docker", "linux", "git", "aws", "azure", "gcp",
    "stm32", "raspberry pi", "jetson", "microcontroller", "iot",
    "quantization", "edge ai", "sensors", "real-time",
    "rest api", "api", "streamlit", "backend", "frontend"
]


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def generate_embedding(text):
    """
    Convert text into a numerical vector embedding.
    """
    cleaned_text = clean_text(text)
    embedding = model.encode(cleaned_text)
    return np.array(embedding)


def calculate_cosine_similarity(text_a, text_b):
    """
    Compare two text embeddings using cosine similarity.
    """
    embedding_a = generate_embedding(text_a).reshape(1, -1)
    embedding_b = generate_embedding(text_b).reshape(1, -1)

    score = cosine_similarity(embedding_a, embedding_b)[0][0]
    return float(score)


def convert_score_to_percentage(score: float) -> float:
    """
    Convert cosine similarity to user-friendly percentage.
    """
    percentage = score * 100
    percentage = max(0.0, min(100.0, percentage))
    return round(percentage, 2)


def extract_matching_keywords(resume_text, job_description, top_k=10):
    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_description)

    matched_keywords = []

    for skill in COMMON_SKILLS:
        if skill in resume_clean and skill in job_clean:
            matched_keywords.append(skill)

    return matched_keywords[:top_k]


def match_resume_to_job(resume_text, job_description):

    raw_similarity = calculate_cosine_similarity(resume_text, job_description)
    match_percentage = convert_score_to_percentage(raw_similarity)
    matched_keywords = extract_matching_keywords(resume_text, job_description)

    return {
        "raw_similarity": round(raw_similarity, 4),
        "match_percentage": match_percentage,
        "matched_keywords": matched_keywords,
    }

if __name__ == "__main__":
    print("===== Matcher Sanity Check =====")

    resume_text = """
    AI Engineer with experience in Python, PyTorch, TensorFlow,
    computer vision, NLP, embeddings, FastAPI, Streamlit,
    and model deployment.
    """

    job_description = """
    We are looking for an AI Engineer with experience in Python,
    machine learning, deep learning, PyTorch, TensorFlow,
    computer vision, NLP, embeddings, sentence transformers,
    model deployment, vector search, and MLOps.
    """

    print("Model name:", MODEL_NAME)

    resume_embedding = generate_embedding(resume_text)
    job_embedding = generate_embedding(job_description)

    print("Resume embedding shape:", resume_embedding.shape)
    print("Job embedding shape:", job_embedding.shape)

    raw_similarity = calculate_cosine_similarity(resume_text, job_description)
    match_percentage = convert_score_to_percentage(raw_similarity)
    matched_keywords = extract_matching_keywords(resume_text, job_description)

    print("Raw similarity:", round(raw_similarity, 4))
    print("Match percentage:", match_percentage)
    print("Matched keywords:", matched_keywords)

    result = match_resume_to_job(resume_text, job_description)

    print("\nFinal result:")
    print(result)

    print("===== End Matcher Sanity Check =====")