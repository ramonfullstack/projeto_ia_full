from typing import Protocol, runtime_checkable
from uuid import UUID

from aios_api.domain.entities import User


@runtime_checkable
class UserRepositoryPort(Protocol):
    async def get_by_id(self, user_id: UUID) -> User | None: ...

    async def get_by_email(self, email: str) -> User | None: ...
