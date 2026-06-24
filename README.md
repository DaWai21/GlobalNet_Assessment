\# Resume Screening AI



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



\## Project Structure



```text

resume\_screening\_ai/

│

├── backend/

│   ├── \_\_init\_\_.py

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

└── .gitignore

