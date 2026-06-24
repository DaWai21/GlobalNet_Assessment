from pathlib import Path
from docx import Document
from pypdf import PdfReader


def extract_text_from_pdf(file_path):
    """
    Extract text from a PDF resume.
    """
    reader = PdfReader(file_path)
    pages_text = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages_text.append(text)

    return "\n".join(pages_text).strip()


def extract_text_from_docx(file_path):
    """
    Extract text from a DOCX resume.
    """
    document = Document(file_path)
    paragraphs = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()
        if text:
            paragraphs.append(text)

    return "\n".join(paragraphs).strip()


def extract_text(file_path):
    """
    Detect file type and extract text.
    Supports PDF, DOCX, and TXT for easier testing.
    """
    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        return extract_text_from_pdf(file_path)

    if suffix == ".docx":
        return extract_text_from_docx(file_path)

    if suffix == ".txt":
        return Path(file_path).read_text(encoding="utf-8", errors="ignore")

    raise ValueError(f"Unsupported file type: {suffix}")

if __name__ == "__main__":
    print("===== Parser Sanity Check =====")

    test_files = [
        "sample_resume.txt",
        "sample_ai_resume.docx",
        "sample_ai_resume.pdf",
    ]

    for file_path in test_files:
        path = Path(file_path)

        print(f"\nTesting: {file_path}")

        if not path.exists():
            print("File not found, skipping.")
            continue

        try:
            text = extract_text(file_path)
            print(f"Extracted characters: {len(text)}")
            print(f"Preview: {text[:300]}")
        except Exception as e:
            print(f"Failed to parse {file_path}")
            print(e)

    print("\n===== End Parser Sanity Check =====")