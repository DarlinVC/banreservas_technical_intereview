from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.user import User
from src.domain.repositories.user_domain_repository import UserRepository
from src.infrastructure.database.models.user import DBUsers


class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, user: User) -> User:
        db_user = DBUsers(
            name=user.name,
            last_name=user.last_name,
            email=user.email,
            password=user.password,
        )

        self.db.add(db_user)

        await self.db.flush()
        await self.db.refresh(db_user)

        return self._to_domain(db_user, include_password=False)

    async def get_by_email(self, email: str) -> User | None:
        query = select(DBUsers).where(DBUsers.email == email)

        result = await self.db.execute(query)
        db_user = result.scalar_one_or_none()

        if db_user is None:
            return None

        return self._to_domain(db_user, include_password=True)

    async def get_by_id(self, user_id: UUID) -> User | None:
        query = select(DBUsers).where(DBUsers.id == user_id)

        result = await self.db.execute(query)
        db_user = result.scalar_one_or_none()

        if db_user is None:
            return None

        return self._to_domain(db_user, include_password=False)

    def _to_domain(self, db_user: DBUsers, include_password: bool = False) -> User:
        return User(
            id=db_user.id,
            name=db_user.name,
            last_name=db_user.last_name,
            email=db_user.email,
            password=db_user.password if include_password else None,
            created_at=db_user.created_at,
        )