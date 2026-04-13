"""Contrato da fila; implementação RQ/Celery na fase de workers dedicados."""

from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class TaskQueuePort(Protocol):
    async def enqueue(self, task_name: str, payload: dict[str, Any], delay_s: int = 0) -> str: ...
