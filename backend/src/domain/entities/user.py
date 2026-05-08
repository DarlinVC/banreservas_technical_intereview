from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class User:
    id: UUID | None
    name: str
    last_name: str | None
    email: str
    password: str | None = None
    created_at: datetime | None = None