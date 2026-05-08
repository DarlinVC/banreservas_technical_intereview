from sqlalchemy import Column, String, Float, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.infrastructure.database.engine import BaseModel

class DBUsers(BaseModel):
    __tablename__ = "users"

    name = Column(String, nullable=False)
    last_name = Column(String, nullable=True)
    email = Column(String, nullable=False)
    password = Column(String, nullable=False)

    bookings = relationship(
        "DBBooking",
        back_populates="creator",
    )