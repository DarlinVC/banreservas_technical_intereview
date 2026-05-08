from passlib.context import CryptContext


class PasswordHasher:
    def __init__(self):
        self.context = CryptContext(
            schemes=["bcrypt"],
            deprecated="auto",
        )

    def hash(self, password: str) -> str:
        print("PASSWORD VALUE:", repr(password))
        print("PASSWORD TYPE:", type(password))
        print("PASSWORD BYTES:", len(str(password).encode("utf-8")))

        if len(str(password).encode("utf-8")) > 72:
            raise ValueError("Password cannot be longer than 72 bytes")

        return self.context.hash(password)

    def verify(self, plain_password: str, hashed_password: str) -> bool:
        if len(str(plain_password).encode("utf-8")) > 72:
            raise ValueError("Password cannot be longer than 72 bytes")

        return self.context.verify(plain_password, hashed_password)