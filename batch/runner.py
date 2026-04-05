from sqlalchemy.orm import Session

from domain.batch.service import BatchService
from domain.batch.schemas import BatchRunResult


def run_job(job_name: str, db: Session) -> BatchRunResult:
    return BatchService(db).run_job(job_name)
