from fastapi import FastAPI

from api.routers.router import api_router

app = FastAPI(title="Python Boilerplate")
app.include_router(api_router)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
