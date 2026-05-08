from datetime import datetime, timedelta
from uuid import UUID

from jose import jwt


class JWTService:
    SECRET_KEY = "CHANGE_THIS_SECRET_KEY"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60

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
            self.SECRET_KEY,
            algorithm=self.ALGORITHM,
        )

    def decode_token(self, token: str) -> dict:
        return jwt.decode(
            token,
            self.SECRET_KEY,
            algorithms=[self.ALGORITHM],
        )