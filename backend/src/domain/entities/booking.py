from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.domain.entities.user import User


@dataclass
class Booking:
    id: UUID | None
    booking_date: datetime
    creator_id: UUID | None = None
    creator: User | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
