from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from jobfeed.feed import load, search


jobs_path = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
jobs = load(jobs_path)

app = FastAPI()


@app.get("/", include_in_schema=False)
def home() -> RedirectResponse:
    return RedirectResponse(url="/docs")


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    result = search(jobs, city=city, role_contains=q)
    sorted_result = sorted(result, key=lambda job: job["posted_on"], reverse=True)
    return sorted_result