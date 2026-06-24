import shutil
import tempfile
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from backend.jobs import load_jobs, get_job_by_id
from backend.matcher import match_resume_to_job
from backend.parser import extract_text


app = FastAPI(
    title="Resume Screening AI",
    description="AI-powered resume screening system using Sentence Transformers and cosine similarity.",
    version="1.0.0",
)

# Allow frontend apps like Streamlit to call this backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict:
    return {
        "message": "Resume Screening AI API is running",
        "endpoints": ["/jobs", "/match"],
    }


@app.get("/jobs")
def get_jobs() -> dict:
    """
    Return predefined job descriptions.
    """
    jobs = load_jobs()
    return {
        "count": len(jobs),
        "jobs": jobs,
    }


@app.post("/match")
async def match_resume(
    file: UploadFile = File(...),
    job_id: Optional[str] = Form(None),
    job_description: Optional[str] = Form(None),
) -> dict:
    """
    Accept a resume file and either:
    - predefined job_id
    - custom job_description

    Then return match score and keywords.
    """

    if not job_id and not job_description:
        raise HTTPException(
            status_code=400,
            detail="Either job_id or job_description must be provided.",
        )

    # Choose job description source.
    selected_job = None

    if job_id:
        selected_job = get_job_by_id(job_id)

        if selected_job is None:
            raise HTTPException(
                status_code=404,
                detail=f"Job with id '{job_id}' not found.",
            )

        final_job_description = selected_job["description"]

    else:
        final_job_description = job_description

    # Validate file extension.
    suffix = Path(file.filename).suffix.lower()

    if suffix not in [".pdf", ".docx", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Please upload PDF, DOCX, or TXT.",
        )

    # Save uploaded file temporarily.
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        temp_path = temp_file.name
        shutil.copyfileobj(file.file, temp_file)

    try:
        resume_text = extract_text(temp_path)

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from the uploaded resume.",
            )

        result = match_resume_to_job(
            resume_text=resume_text,
            job_description=final_job_description,
        )

        return {
            "filename": file.filename,
            "job": selected_job,
            "custom_job_description_used": selected_job is None,
            "resume_preview": resume_text[:500],
            "result": result,
        }

    finally:
        Path(temp_path).unlink(missing_ok=True)