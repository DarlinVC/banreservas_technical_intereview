from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.database.engine import get_db
from src.infrastructure.database.repositories.user_repository import SQLAlchemyUserRepository
from src.infrastructure.security.password_hasher import PasswordHasher
from src.infrastructure.security.jwt_service import JWTService

from src.application.use_cases.create_user_use_case import CreateUserUseCase
from src.application.use_cases.sign_in_use_case import SignInUserUseCase


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


class CreateUserRequest(BaseModel):
    name: str
    last_name: str | None = None
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)

class UserResponse(BaseModel):
    id: UUID
    name: str
    last_name: str | None = None
    email: EmailStr
    created_at: datetime | None = None

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict


@router.post(
    "/create",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_user(
    request: CreateUserRequest,
    db: AsyncSession = Depends(get_db),
):
    repository = SQLAlchemyUserRepository(db)
    password_hasher = PasswordHasher()

    use_case = CreateUserUseCase(
        user_repository=repository,
        password_hasher=password_hasher,
    )

    try:
        return await use_case.execute(
            name=request.name,
            last_name=request.last_name,
            email=request.email,
            password=request.password,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.post(
    "/login",
    response_model=LoginResponse,
)
async def login_user(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    repository = SQLAlchemyUserRepository(db)
    password_hasher = PasswordHasher()
    jwt_service = JWTService()

    use_case = SignInUserUseCase(
        user_repository=repository,
        password_hasher=password_hasher,
        jwt_service=jwt_service,
    )

    try:
        return await use_case.execute(
            email=request.email,
            password=request.password,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )