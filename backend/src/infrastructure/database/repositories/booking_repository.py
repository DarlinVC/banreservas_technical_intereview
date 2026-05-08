from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.domain.entities.booking import Booking
from src.domain.entities.user import User
from src.domain.repositories.booking_domain_repository import BookingRepository
from src.infrastructure.database.models.booking import DBBooking


class SQLAlchemyBookingRepository(BookingRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, booking: Booking) -> Booking:
        db_booking = DBBooking(
            booking_date=booking.booking_date,
            creator_id=booking.creator_id,
        )

        self.db.add(db_booking)

        await self.db.flush()

        db_booking_with_creator = await self._get_db_booking_with_creator(db_booking.id)
        if db_booking_with_creator is None:
            raise RuntimeError("Created booking could not be loaded")

        return self._to_domain(db_booking_with_creator)

    async def update(self, booking_id: UUID, booking: Booking) -> Booking | None:
        query = (
            select(DBBooking)
            .options(selectinload(DBBooking.creator))
            .where(DBBooking.id == booking_id)
        )

        result = await self.db.execute(query)
        db_booking = result.scalar_one_or_none()

        if db_booking is None:
            return None

        db_booking.booking_date = booking.booking_date

        await self.db.flush()

        db_booking_with_creator = await self._get_db_booking_with_creator(booking_id)
        if db_booking_with_creator is None:
            return None

        return self._to_domain(db_booking_with_creator)

    async def get_by_id(self, booking_id: UUID) -> Booking | None:
        db_booking = await self._get_db_booking_with_creator(booking_id)

        if db_booking is None:
            return None

        return self._to_domain(db_booking)

    async def get_all(self) -> list[Booking]:
        query = select(DBBooking).options(selectinload(DBBooking.creator))

        result = await self.db.execute(query)
        db_bookings = result.scalars().all()

        return [self._to_domain(db_booking) for db_booking in db_bookings]

    async def delete(self, booking_id: UUID) -> bool:
        query = select(DBBooking).where(DBBooking.id == booking_id)

        result = await self.db.execute(query)
        db_booking = result.scalar_one_or_none()

        if db_booking is None:
            return False

        await self.db.delete(db_booking)
        await self.db.flush()

        return True

    def _to_domain(self, db_booking: DBBooking) -> Booking:
        return Booking(
            id=db_booking.id,
            booking_date=db_booking.booking_date,
            creator_id=db_booking.creator_id,
            creator=self._to_user_domain(db_booking.creator),
            created_at=db_booking.created_at,
            updated_at=db_booking.updated_at,
        )

    async def _get_db_booking_with_creator(self, booking_id: UUID) -> DBBooking | None:
        query = (
            select(DBBooking)
            .options(selectinload(DBBooking.creator))
            .where(DBBooking.id == booking_id)
        )

        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    def _to_user_domain(self, db_user) -> User | None:
        if db_user is None:
            return None

        return User(
            id=db_user.id,
            name=db_user.name,
            last_name=db_user.last_name,
            email=db_user.email,
            password=None,
            created_at=db_user.created_at,
        )
