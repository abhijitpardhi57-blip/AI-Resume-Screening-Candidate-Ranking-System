import streamlit as st
from model import rank_resumes

st.set_page_config(page_title="AI Resume Screening & Candidate Ranking", layout="wide")

st.title("AI Resume Screening & Candidate Ranking System")
st.write("Upload PDF or TXT resumes, paste a job description, and get ranked candidates.")

job_description = st.text_area(
    "Job Description",
    height=200,
    placeholder="Paste the job description here..."
)

resume_files = st.file_uploader(
    "Upload Resume Files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if st.button("Rank Candidates"):
    if not job_description.strip():
        st.error("Please enter a job description.")
    elif not resume_files:
        st.error("Please upload at least one resume file.")
    else:
        try:
            results = rank_resumes(job_description, resume_files)
            st.success("Ranking completed!")
            st.dataframe(results, use_container_width=True)

            csv_data = results.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Download Results as CSV",
                data=csv_data,
                file_name="ranked_resumes.csv",
                mime="text/csv"
            )
        except Exception as e:
            st.error(f"Error while processing resumes: {e}")