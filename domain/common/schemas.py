from collections.abc import Sequence
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict

T = TypeVar("T")


class ListResponse(BaseModel, Generic[T]):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    items: list[T]
    total: int

    @classmethod
    def of(cls, items: Sequence[T]) -> "ListResponse[T]":
        values = list(items)
        return cls(items=values, total=len(values))


class PageResponse(BaseModel, Generic[T]):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    items: list[T]
    total: int
    page: int
    size: int

    @classmethod
    def of(
        cls,
        items: Sequence[T],
        total: int,
        page: int,
        size: int,
    ) -> "PageResponse[T]":
        return cls(items=list(items), total=total, page=page, size=size)
