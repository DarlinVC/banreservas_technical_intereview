from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.booking import Booking


class BookingRepository(ABC):

    @abstractmethod
    async def create(self, booking: Booking) -> Booking:
        pass

    @abstractmethod
    async def update(self, booking_id: UUID, booking: Booking) -> Booking | None:
        pass

    @abstractmethod
    async def get_by_id(self, booking_id: UUID) -> Booking | None:
        pass

    @abstractmethod
    async def get_all(self) -> list[Booking]:
        pass

    @abstractmethod
    async def delete(self, booking_id: UUID) -> bool:
        pass