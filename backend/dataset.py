from pathlib import Path
import pandas as pd
import re


BASE_DIR = Path(__file__).resolve().parent.parent

RESUME_CSV_PATH = (
    BASE_DIR
    / "dataset"
    / "resume_dataset"
    / "Resume"
    / "Resume.csv"
)


def clean_resume_text(text):
    text = str(text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def load_resume_dataset(limit = None):
    if not RESUME_CSV_PATH.exists():
        raise FileNotFoundError(f"Resume CSV not found: {RESUME_CSV_PATH}")

    df = pd.read_csv(RESUME_CSV_PATH)

    records = []

    for _, row in df.iterrows():
        resume_text = clean_resume_text(row.get("Resume_str", ""))
        category = str(row.get("Category", "Unknown")).strip()
        resume_id = str(row.get("ID", "")).strip()

        if not resume_text:
            continue

        records.append(
            {
                "id": resume_id,
                "category": category,
                "text": resume_text,
            }
        )

        if limit is not None and len(records) >= limit:
            break

    return records


def load_resume_subset(categories, samples_per_category=20):
    records = load_resume_dataset()
    selected = []

    for category in categories:
        category_records = [
            r for r in records
            if r["category"].lower() == category.lower()
        ]

        selected.extend(category_records[:samples_per_category])

    return selected


def get_dataset_summary():
    records = load_resume_dataset()

    category_counts = {}

    for record in records:
        category = record["category"]
        category_counts[category] = category_counts.get(category, 0) + 1

    return {
        "total_resumes": len(records),
        "categories": category_counts,
    }


if __name__ == "__main__":
    print("===== Dataset Sanity Check =====")

    records = load_resume_dataset()

    print(f"Total resumes: {len(records)}")

    if records:
        print("\nFirst record:")
        print(f"ID: {records[0]['id']}")
        print(f"Category: {records[0]['category']}")
        print(f"Text length: {len(records[0]['text'])} characters")
        print(f"Text preview: {records[0]['text'][:300]}")

    print("\nCategory summary:")
    summary = get_dataset_summary()

    for category, count in summary["categories"].items():
        print(f"{category}: {count}")

    print("\nSubset check:")
    subset = load_resume_subset(
        categories=[
            "INFORMATION-TECHNOLOGY",
            "ENGINEERING",
            "FINANCE",
            "DESIGNER",
            "HR",
        ],
        samples_per_category=20,
    )

    print(f"Subset size: {len(subset)}")

    subset_counts = {}

    for record in subset:
        category = record["category"]
        subset_counts[category] = subset_counts.get(category, 0) + 1

    print("Subset categories:")

    for category, count in subset_counts.items():
        print(f"{category}: {count}")

    print("===== End Sanity Check =====")