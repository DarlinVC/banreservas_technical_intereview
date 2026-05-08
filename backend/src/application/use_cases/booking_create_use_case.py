from datetime import datetime
from uuid import UUID

from src.domain.entities.booking import Booking
from src.domain.repositories.booking_domain_repository import BookingRepository


class CreateBookingUseCase:
    def __init__(self, booking_repository: BookingRepository):
        self.booking_repository = booking_repository

    async def execute(self, booking_date: datetime, creator_id: UUID) -> Booking:
        booking = Booking(
            id=None,
            booking_date=booking_date,
            creator_id=creator_id,
        )

        return await self.booking_repository.create(booking)
