from src.domain.repositories.user_domain_repository import UserRepository
from src.infrastructure.security.password_hasher import PasswordHasher
from src.infrastructure.security.jwt_service import JWTService


class SignInUserUseCase:
    def __init__(
        self,
        user_repository: UserRepository,
        password_hasher: PasswordHasher,
        jwt_service: JWTService,
    ):
        self.user_repository = user_repository
        self.password_hasher = password_hasher
        self.jwt_service = jwt_service

    async def execute(self, email: str, password: str) -> dict:
        user = await self.user_repository.get_by_email(email)

        if user is None:
            raise ValueError("Invalid credentials")

        if user.password is None:
            raise ValueError("Invalid credentials")

        password_is_valid = self.password_hasher.verify(
            plain_password=password,
            hashed_password=user.password,
        )

        if password_is_valid is False:
            raise ValueError("Invalid credentials")

        access_token = self.jwt_service.create_access_token(
            user_id=user.id,
            email=user.email,
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "name": user.name,
                "last_name": user.last_name,
                "email": user.email,
            },
        }