\# GlobalNet_Assessment



Resume Screening AI is an AI-powered application that compares uploaded resumes against job descriptions and returns a semantic match score with matched keywords.



The system supports PDF, DOCX, and TXT resumes. It uses a pretrained Sentence Transformer model to generate text embeddings and cosine similarity to calculate how closely a resume matches a selected or custom job description.



\## Features



\- Upload resume files in PDF, DOCX, or TXT format

\- Extract text from uploaded resumes

\- Select predefined job descriptions

\- Paste a custom job description

\- Generate resume and job description embeddings using Sentence Transformers

\- Calculate match score using cosine similarity

\- Display match percentage with a progress bar

\- Show matched skills/keywords

\- FastAPI backend with REST API endpoints

\- Streamlit frontend for interactive use



\## Tech Stack



\- Python

\- FastAPI

\- Streamlit

\- Sentence Transformers

\- scikit-learn

\- pandas

\- pypdf

\- python-docx



## Project Structure

```text
GlobalNet_Assessment/
│
├── backend/
│   ├── __init__.py
│   ├── main.py          # FastAPI backend
│   ├── parser.py        # PDF/DOCX/TXT text extraction
│   ├── matcher.py       # Embeddings, cosine similarity, keyword matching
│   ├── jobs.py          # Loads predefined job descriptions
│   └── dataset.py       # Kaggle resume dataset loader
│
├── frontend/
│   └── app.py           # Streamlit frontend
│
├── data/
│   └── jobs.json        # Predefined job descriptions
│
├── requirements.txt
├── README.md
├── test_api.py
└── .gitignore
```

## Installation

Clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Backend

Start the FastAPI backend:

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

Available API endpoints:

```text
GET  /jobs
POST /match
```

## Run the Frontend

Open a second terminal and run:

```bash
streamlit run frontend/app.py
```

The frontend will run at:

```text
http://localhost:8501
```

## Dataset Note

A public Kaggle dataset, **Resume Dataset by Sneh A. Anbhawal**, was used for development and testing.

Dataset link: `https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset`

The full dataset is not included in this repository because it is large and may contain resume-like personal information.

The expected local dataset structure is:

```text
dataset/
└── resume_dataset/
    ├── data/
    └── Resume/
        └── Resume.csv
```

## Limitations

* Scanned image-based PDFs may not extract text correctly because OCR is not implemented.
* Match percentage is based on semantic similarity and should be used as a screening aid, not a final hiring decision.
* Keyword matching is based on a predefined skill list.



