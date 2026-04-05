from fastapi import APIRouter

from api.routers.batches import router as batches_router
from api.routers.items import router as items_router
from api.routers.samples import router as samples_router

api_router = APIRouter()
api_router.include_router(items_router)
api_router.include_router(batches_router)
api_router.include_router(samples_router)
