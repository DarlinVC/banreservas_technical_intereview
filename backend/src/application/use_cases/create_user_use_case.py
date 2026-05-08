from src.domain.entities.user import User
from src.domain.repositories.user_domain_repository import UserRepository
from src.infrastructure.security.password_hasher import PasswordHasher


class CreateUserUseCase:
    def __init__(
        self,
        user_repository: UserRepository,
        password_hasher: PasswordHasher,
    ):
        self.user_repository = user_repository
        self.password_hasher = password_hasher

    async def execute(
        self,
        name: str,
        last_name: str | None,
        email: str,
        password: str,
    ) -> User:
        existing_user = await self.user_repository.get_by_email(email)

        if existing_user is not None:
            raise ValueError("Email already registered")

        hashed_password = self.password_hasher.hash(password)

        user = User(
            id=None,
            name=name,
            last_name=last_name,
            email=email,
            password=hashed_password,
        )

        return await self.user_repository.create(user)