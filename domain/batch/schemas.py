from pydantic import BaseModel


class BatchRunResult(BaseModel):
    job_name: str
    status: str
    processed_count: int
