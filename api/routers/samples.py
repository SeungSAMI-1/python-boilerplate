from fastapi import APIRouter


router = APIRouter(prefix="/api/v1/samples", tags=["samples"])


@router.get("/ping")
def sample_ping() -> dict[str, str]:
    return {"message": "api sample ok"}
