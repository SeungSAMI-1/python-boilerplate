from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from domain.db.session import get_db
from domain.batch.service import BatchService
from domain.batch.schemas import BatchRunResult
from domain.exceptions import JobNotFoundError

router = APIRouter(prefix="/api/v1/batches", tags=["batches"])


@router.post("/sample/run", response_model=BatchRunResult)
def run_sample_batch(db: Session = Depends(get_db)) -> BatchRunResult:
    try:
        return BatchService(db).run_job("sample_batch")
    except JobNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))
