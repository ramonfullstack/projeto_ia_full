from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(slots=True)
class Workspace:
    """Ambiente colaborativo dentro de um tenant."""

    id: UUID
    tenant_id: UUID
    name: str
    slug: str
    created_at: datetime
