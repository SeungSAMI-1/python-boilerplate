from sqlalchemy.orm import Session

from domain.batch.schemas import BatchRunResult
from domain.items.repository import ItemRepository


def run_sample_batch(db: Session) -> BatchRunResult:
    processed_count = ItemRepository(db).count()
    return BatchRunResult(
        job_name="sample_batch",
        status="completed",
        processed_count=processed_count,
    )
