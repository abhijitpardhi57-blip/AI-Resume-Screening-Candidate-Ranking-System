import re
import pandas as pd
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILL_KEYWORDS = [
    "python", "java", "sql", "machine learning", "deep learning", "nlp", "data science",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "streamlit", "flask",
    "django", "keras", "excel", "power bi", "tableau", "aws", "azure", "docker",
    "git", "communication", "leadership", "problem solving", "statistics", "matplotlib"
]

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s+.-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def extract_skills(text):
    text = clean_text(text)
    found = []
    for skill in SKILL_KEYWORDS:
        if skill in text:
            found.append(skill)
    return found

def read_resume_file(file_obj):
    if file_obj.name.lower().endswith(".pdf"):
        pdf_reader = PdfReader(file_obj)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
        return text

    content = file_obj.read()
    if isinstance(content, bytes):
        content = content.decode("utf-8", errors="ignore")
    return content

def rank_resumes(job_description, resume_files):
    docs = [clean_text(job_description)]
    resume_texts = []
    resume_names = []

    for f in resume_files:
        text = read_resume_file(f)
        resume_texts.append(clean_text(text))
        resume_names.append(f.name)

    docs.extend(resume_texts)

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(docs)
    scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    jd_skills = set(extract_skills(job_description))

    results = []
    for name, text, score in zip(resume_names, resume_texts, scores):
        resume_skills = set(extract_skills(text))
        matched = sorted(list(jd_skills.intersection(resume_skills)))
        missing = sorted(list(jd_skills.difference(resume_skills)))

        results.append({
            "candidate": name,
            "match_score": round(float(score) * 100, 2),
            "matched_skills": ", ".join(matched) if matched else "-",
            "missing_skills": ", ".join(missing) if missing else "-"
        })

    df = pd.DataFrame(results).sort_values(by="match_score", ascending=False).reset_index(drop=True)
    df["rank"] = df.index + 1
    return df[["rank", "candidate", "match_score", "matched_skills", "missing_skills"]]