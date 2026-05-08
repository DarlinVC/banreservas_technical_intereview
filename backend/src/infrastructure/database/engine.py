from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, DateTime, ForeignKey, UUID
from datetime import datetime
import uuid
import logging

from src.config import get_required_env

logger = logging.getLogger(__name__)

Base = declarative_base()

class BaseModel(Base):
    __abstract__ = True

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime, default=datetime.utcnow)

class BaseModelWithTenant(BaseModel):
    __abstract__ = True

    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenants.id'), nullable=False)

# Database connection configuration
DATABASE_URL = (
    get_required_env("DATABASE_URL")
    .replace("postgresql://", "postgresql+asyncpg://")
    .split("?")[0]
)

engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_recycle=1800,
    pool_size=20,
    max_overflow=40,
    pool_timeout=30,
)
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            logger.error(f"Transaction failed, executing rollback. Root cause: {repr(e)}")
            await session.rollback()
            raise
        finally:
            await session.close()
