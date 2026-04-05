from sqlalchemy.orm import Session

from domain.common.schemas import ListResponse
from domain.exceptions import NotFoundError
from domain.items.repository import ItemRepository
from domain.items.schemas import ItemCreate, ItemRead, ItemUpdate


class ItemService:
    def __init__(self, db: Session) -> None:
        self.repository = ItemRepository(db)

    def create_item(self, payload: ItemCreate) -> ItemRead:
        return ItemRead.model_validate(self.repository.create(payload))

    def list_items(self) -> ListResponse[ItemRead]:
        items = [ItemRead.model_validate(item) for item in self.repository.list()]
        return ListResponse.of(items)

    def get_item(self, item_id: int) -> ItemRead:
        item = self.repository.get(item_id)
        if item is None:
            raise NotFoundError("Item not found")
        return ItemRead.model_validate(item)

    def update_item(self, item_id: int, payload: ItemUpdate) -> ItemRead:
        item = self.repository.get(item_id)
        if item is None:
            raise NotFoundError("Item not found")
        return ItemRead.model_validate(self.repository.update(item, payload))

    def delete_item(self, item_id: int) -> None:
        item = self.repository.get(item_id)
        if item is None:
            raise NotFoundError("Item not found")
        self.repository.delete(item)
