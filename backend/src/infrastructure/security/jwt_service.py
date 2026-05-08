from datetime import datetime, timedelta
from uuid import UUID

from jose import jwt

from src.config import get_required_env


class JWTService:
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60

    def __init__(self):
        self.secret_key = get_required_env("SECRET_KEY")

    def create_access_token(self, user_id: UUID, email: str) -> str:
        expire = datetime.utcnow() + timedelta(
            minutes=self.ACCESS_TOKEN_EXPIRE_MINUTES
        )

        payload = {
            "sub": str(user_id),
            "email": email,
            "exp": expire,
        }

        return jwt.encode(
            payload,
            self.secret_key,
            algorithm=self.ALGORITHM,
        )

    def decode_token(self, token: str) -> dict:
        return jwt.decode(
            token,
            self.secret_key,
            algorithms=[self.ALGORITHM],
        )
