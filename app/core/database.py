from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase

from app.core.config import settings

engine = create_engine(settings.database_url)

# Connection pool
SessionLocal = sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    """Base model for all models"""

def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session
