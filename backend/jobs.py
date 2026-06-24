import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
JOBS_PATH = BASE_DIR / "data" / "jobs.json"


def load_jobs():
    if not JOBS_PATH.exists():
        raise FileNotFoundError(f"Jobs file not found: {JOBS_PATH}")

    with open(JOBS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def get_job_by_id(job_id):
    jobs = load_jobs()

    for job in jobs:
        if job["id"] == job_id:
            return job

    return None

if __name__ == "__main__":
    print("===== Jobs Sanity Check =====")

    jobs = load_jobs()

    print(f"Total jobs: {len(jobs)}")

    for job in jobs:
        print(f"{job['id']} -> {job['title']}")

    print("\nTest get_job_by_id:")
    job = get_job_by_id("ai_engineer")
    print(job)

    print("===== End Jobs Sanity Check =====")