import requests
import streamlit as st


API_BASE_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Resume Screening AI",
    page_icon="📄",
    layout="centered",
)


st.title("📄 Resume Screening AI")
st.write(
    "Upload a resume, select or paste a job description, and get an AI-powered match score."
)


@st.cache_data
def fetch_jobs():
    response = requests.get(f"{API_BASE_URL}/jobs", timeout=10)
    response.raise_for_status()
    return response.json()["jobs"]


try:
    jobs = fetch_jobs()
except Exception as e:
    st.error("Could not connect to FastAPI backend.")
    st.warning("Make sure the backend is running with:")
    st.code("uvicorn backend.main:app --reload")
    st.exception(e)
    st.stop()


st.divider()

mode = st.radio(
    "Job description source",
    ["Use predefined job", "Paste custom job description"],
)


selected_job = None
custom_job_description = None


if mode == "Use predefined job":
    job_titles = [job["title"] for job in jobs]
    selected_title = st.selectbox("Select a job description", job_titles)

    selected_job = next(job for job in jobs if job["title"] == selected_title)

    with st.expander("View selected job description", expanded=False):
        st.write(selected_job["description"])

else:
    custom_job_description = st.text_area(
        "Paste custom job description",
        height=180,
        placeholder=(
            "Example: We are looking for an AI Engineer with experience in Python, "
            "machine learning, NLP, embeddings, FastAPI, and model deployment."
        ),
    )


uploaded_file = st.file_uploader(
    "Upload resume",
    type=["pdf", "docx", "txt"],
)


st.caption("Supported file types: PDF, DOCX, TXT")


if st.button("Match Resume", type="primary"):
    if uploaded_file is None:
        st.warning("Please upload a resume file first.")
        st.stop()

    if mode == "Paste custom job description":
        if custom_job_description is None or not custom_job_description.strip():
            st.warning("Please paste a job description first.")
            st.stop()

    with st.spinner("Analyzing resume..."):
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type or "application/octet-stream",
            )
        }

        if mode == "Use predefined job":
            data = {"job_id": selected_job["id"]}
        else:
            data = {"job_description": custom_job_description}

        try:
            response = requests.post(
                f"{API_BASE_URL}/match",
                files=files,
                data=data,
                timeout=60,
            )
            response.raise_for_status()

        except requests.exceptions.RequestException as e:
            st.error("Backend request failed.")
            st.exception(e)
            st.stop()

        result_data = response.json()

    result = result_data["result"]
    match_percentage = result["match_percentage"]
    matched_keywords = result["matched_keywords"]

    st.divider()
    st.subheader("Match Result")

    st.metric("Match Score", f"{match_percentage}%")
    st.progress(match_percentage / 100)

    if match_percentage >= 75:
        st.success("Strong match for this role.")
    elif match_percentage >= 50:
        st.info("Moderate match. The resume has some relevant skills.")
    else:
        st.warning("Low match. The resume may not fit this job description well.")

    st.subheader("Matched Keywords")

    if matched_keywords:
        keyword_html = " ".join(
            [
                f"<span style='background-color:#263238; color:white; "
                f"padding:6px 10px; border-radius:12px; margin:4px; "
                f"display:inline-block;'>{keyword}</span>"
                for keyword in matched_keywords
            ]
        )
        st.markdown(keyword_html, unsafe_allow_html=True)
    else:
        st.write("No predefined skill keywords matched.")

    with st.expander("Resume preview"):
        st.write(result_data["resume_preview"])

    with st.expander("Raw API response"):
        st.json(result_data)