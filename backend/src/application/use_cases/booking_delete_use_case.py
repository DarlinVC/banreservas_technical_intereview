from uuid import UUID

from src.domain.repositories.booking_domain_repository import BookingRepository


class DeleteBookingUseCase:
    def __init__(self, booking_repository: BookingRepository):
        self.booking_repository = booking_repository

    async def execute(self, booking_id: UUID) -> bool:
        return await self.booking_repository.delete(booking_id)