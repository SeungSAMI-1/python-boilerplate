from sqlalchemy.orm import Session

from domain.batch.jobs import run_sample_batch
from domain.batch.schemas import BatchRunResult
from domain.exceptions import JobNotFoundError


class BatchService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.jobs = {
            "sample_batch": run_sample_batch,
        }

    def run_job(self, job_name: str) -> BatchRunResult:
        job = self.jobs.get(job_name)
        if job is None:
            available_jobs = ", ".join(sorted(self.jobs))
            raise JobNotFoundError(
                f"Unknown job '{job_name}'. Available jobs: {available_jobs}"
            )
        return job(self.db)
