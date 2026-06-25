# AI Resume Screening & Candidate Ranking System

An AI-powered resume screening project built with Python and Streamlit that helps recruiters quickly analyze resumes, compare candidates against a job description, and rank them based on match score.

## Overview

This project automates the resume shortlisting process by:
- Accepting PDF and TXT resume uploads
- Extracting text from resumes using PyPDF2
- Comparing resumes with a job description using TF-IDF and cosine similarity
- Ranking candidates based on relevance
- Displaying matched skills and missing skills for better hiring decisions

## Features

- Upload multiple resumes in PDF or TXT format
- Paste a job description
- Extract text from resumes automatically
- Rank candidates based on match score
- Show matched skills and missing skills
- Download ranked results as CSV

## Tech Stack

- Python
- Streamlit
- pandas
- scikit-learn
- PyPDF2
- TF-IDF
- Cosine Similarity

## Project Structure

```text
AI-Resume-Screening-Candidate-Ranking-System/
├── app.py
├── model.py
├── requirements.txt
├── README.md
└── data/
    └── sample_resumes/
        ├── resume1.txt
        ├── resume2.txt
        └── resume3.txt
```

## How It Works

1. The user enters a job description.
2. The user uploads one or more resumes.
3. The system extracts resume text from PDF or TXT files.
4. TF-IDF converts the job description and resumes into numerical vectors.
5. Cosine similarity measures how closely each resume matches the job description.
6. The system ranks all candidates from highest to lowest match score.

## Installation

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Start the Streamlit app with:

```bash
streamlit run app.py
```

## Example Output

The app displays:
- Candidate name
- Match score
- Matched skills
- Missing skills
- Final ranking

## Use Case

This project can be used by:
- Recruiters
- HR teams
- Hiring managers
- Students learning machine learning and NLP
- Developers building AI-based screening tools

## Future Improvements

- Add OCR support for scanned PDF resumes
- Use NLP models like spaCy or transformers for better skill extraction
- Add database support for storing candidate history
- Add login/authentication for HR users
- Build a dashboard for analytics and visual reports

## Author

Abhijit Pardhi