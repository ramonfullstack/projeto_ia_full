from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(slots=True)
class Tenant:
    """Organização de nível superior (billing, isolamento forte)."""

    id: UUID
    name: str
    slug: str
    created_at: datetime
