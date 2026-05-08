from datetime import datetime, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel, ConfigDict, field_validator
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.database.engine import get_db
from src.infrastructure.database.repositories.booking_repository import SQLAlchemyBookingRepository

from src.application.use_cases.booking_create_use_case import CreateBookingUseCase
from src.application.use_cases.booking_update_use_case import UpdateBookingUseCase
from src.application.use_cases.booking_list_use_case import GetAllBookingsUseCase
from src.application.use_cases.booking_delete_use_case import DeleteBookingUseCase


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"],
)


class CreateBookingRequest(BaseModel):
    booking_date: datetime

    @field_validator("booking_date")
    @classmethod
    def normalize_booking_date(cls, value: datetime) -> datetime:
        return validate_booking_date(value)


class UpdateBookingRequest(BaseModel):
    booking_date: datetime

    @field_validator("booking_date")
    @classmethod
    def normalize_booking_date(cls, value: datetime) -> datetime:
        return validate_booking_date(value)


class BookingCreatorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    last_name: str | None = None
    email: str
    created_at: datetime | None = None


class BookingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    booking_date: datetime
    creator: BookingCreatorResponse | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


def normalize_datetime_for_db(value: datetime) -> datetime:
    if value.tzinfo is None or value.utcoffset() is None:
        return value

    return value.astimezone(timezone.utc).replace(tzinfo=None)


def validate_booking_date(value: datetime) -> datetime:
    normalized_value = normalize_datetime_for_db(value)
    current_datetime = (
        datetime.now()
        if value.tzinfo is None or value.utcoffset() is None
        else datetime.now(timezone.utc).replace(tzinfo=None)
    )

    if normalized_value < current_datetime:
        raise ValueError("booking_date cannot be in the past")

    return normalized_value


def get_authenticated_user_id(request: Request) -> UUID:
    user_id = getattr(request.state, "user_id", None)

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authenticated user not found",
        )

    try:
        return UUID(str(user_id))
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authenticated user",
        )


@router.post(
    "/",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_booking(
    request_context: Request,
    request: CreateBookingRequest,
    db: AsyncSession = Depends(get_db),
):
    repository = SQLAlchemyBookingRepository(db)
    use_case = CreateBookingUseCase(repository)

    return await use_case.execute(
        booking_date=request.booking_date,
        creator_id=get_authenticated_user_id(request_context),
    )


@router.put(
    "/{booking_id}",
    response_model=BookingResponse,
)
async def update_booking(
    booking_id: UUID,
    request: UpdateBookingRequest,
    db: AsyncSession = Depends(get_db),
):
    repository = SQLAlchemyBookingRepository(db)
    use_case = UpdateBookingUseCase(repository)

    booking = await use_case.execute(
        booking_id=booking_id,
        booking_date=request.booking_date,
    )

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found",
        )

    return booking


@router.get(
    "/",
    response_model=list[BookingResponse],
)
async def get_all_bookings(
    db: AsyncSession = Depends(get_db),
):
    repository = SQLAlchemyBookingRepository(db)
    use_case = GetAllBookingsUseCase(repository)

    return await use_case.execute()


@router.delete(
    "/{booking_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_booking(
    booking_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    repository = SQLAlchemyBookingRepository(db)
    use_case = DeleteBookingUseCase(repository)

    deleted = await use_case.execute(booking_id)

    if deleted is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found",
        )

    return None
