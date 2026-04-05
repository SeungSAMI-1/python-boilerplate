from sqlalchemy import func, select
from sqlalchemy.orm import Session

from domain.items.model import Item
from domain.items.schemas import ItemCreate, ItemUpdate


class ItemRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, payload: ItemCreate) -> Item:
        item = Item(name=payload.name, description=payload.description)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def list(self) -> list[Item]:
        return list(self.db.scalars(select(Item).order_by(Item.id.desc())).all())

    def count(self) -> int:
        return int(self.db.scalar(select(func.count(Item.id))) or 0)

    def get(self, item_id: int) -> Item | None:
        return self.db.get(Item, item_id)

    def update(self, item: Item, payload: ItemUpdate) -> Item:
        item.name = payload.name
        item.description = payload.description
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item: Item) -> None:
        self.db.delete(item)
        self.db.commit()
