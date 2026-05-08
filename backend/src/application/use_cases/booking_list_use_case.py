from src.domain.entities.booking import Booking
from src.domain.repositories.booking_domain_repository import BookingRepository


class GetAllBookingsUseCase:
    def __init__(self, booking_repository: BookingRepository):
        self.booking_repository = booking_repository

    async def execute(self) -> list[Booking]:
        return await self.booking_repository.get_all()