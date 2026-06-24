import requests


API_URL = "http://127.0.0.1:8000/match"

with open("sample_resume.txt", "rb") as f:
    files = {"file": ("sample_resume.txt", f, "text/plain")}
    data = {"job_id": "ai_engineer"}

    response = requests.post(API_URL, files=files, data=data, timeout=60)

print("Status code:", response.status_code)
print(response.json())