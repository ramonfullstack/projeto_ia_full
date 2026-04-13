from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel, Field


class MemoryWrite(BaseModel):
    workspace_id: str
    user_id: str
    kind: str  # episodic | semantic | working
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class MemoryRecallQuery(BaseModel):
    workspace_id: str
    user_id: str
    query: str
    top_k: int = 5


@runtime_checkable
class MemoryStorePort(Protocol):
    async def write(self, item: MemoryWrite) -> str: ...

    async def recall(self, q: MemoryRecallQuery) -> list[dict[str, Any]]: ...
