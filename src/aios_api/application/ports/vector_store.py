from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel, Field


class VectorUpsert(BaseModel):
    collection: str
    ids: list[str]
    vectors: list[list[float]]
    payloads: list[dict[str, Any]] = Field(default_factory=list)


class VectorQuery(BaseModel):
    collection: str
    vector: list[float]
    limit: int = 10
    filter_expr: dict[str, Any] | None = None


class VectorSearchHit(BaseModel):
    id: str
    score: float
    payload: dict[str, Any] = Field(default_factory=dict)


@runtime_checkable
class VectorStorePort(Protocol):
    async def upsert(self, batch: VectorUpsert) -> None: ...

    async def search(self, query: VectorQuery) -> list[VectorSearchHit]: ...

    async def delete_collection(self, name: str) -> None: ...
