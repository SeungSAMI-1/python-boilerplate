import json
import sys

from fastapi import FastAPI

from batch.runner import run_job
from batch.routers.jobs import router as jobs_router
from domain.exceptions import JobNotFoundError
from domain.db.session import SessionLocal

app = FastAPI(title="Python Boilerplate Batch")
app.include_router(jobs_router, prefix="/batch/v1")


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python -m batch.main <job_name>")
        return 1

    db = SessionLocal()
    try:
        result = run_job(sys.argv[1], db)
    except JobNotFoundError as error:
        print(str(error))
        return 1
    finally:
        db.close()

    print(json.dumps(result.model_dump()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
