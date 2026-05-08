from datetime import datetime
from uuid import UUID

from src.domain.entities.booking import Booking
from src.domain.repositories.booking_domain_repository import BookingRepository

class UpdateBookingUseCase:
    def __init__(self, booking_repository: BookingRepository):
        self.booking_repository = booking_repository

    async def execute(self, booking_id: UUID, booking_date: datetime) -> Booking | None:
        booking = Booking(
            id=booking_id,
            booking_date=booking_date,
        )

        return await self.booking_repository.update(booking_id, booking)