from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from domain.common.schemas import ListResponse
from domain.db.session import get_db
from domain.exceptions import NotFoundError
from domain.items.schemas import ItemCreate, ItemRead, ItemUpdate
from domain.items.service import ItemService

router = APIRouter(prefix="/api/v1/items", tags=["items"])


def get_item_service(db: Session = Depends(get_db)) -> ItemService:
    return ItemService(db)


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(
    payload: ItemCreate,
    service: ItemService = Depends(get_item_service),
) -> ItemRead:
    return service.create_item(payload)


@router.get("", response_model=ListResponse[ItemRead])
def list_items(
    service: ItemService = Depends(get_item_service),
) -> ListResponse[ItemRead]:
    return service.list_items()


@router.get("/{item_id}", response_model=ItemRead)
def get_item(
    item_id: int,
    service: ItemService = Depends(get_item_service),
) -> ItemRead:
    try:
        return service.get_item(item_id)
    except NotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))


@router.put("/{item_id}", response_model=ItemRead)
def update_item(
    item_id: int,
    payload: ItemUpdate,
    service: ItemService = Depends(get_item_service),
) -> ItemRead:
    try:
        return service.update_item(item_id, payload)
    except NotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int,
    service: ItemService = Depends(get_item_service),
) -> Response:
    try:
        service.delete_item(item_id)
    except NotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))
    return Response(status_code=status.HTTP_204_NO_CONTENT)
