from sqlmodel import create_engine, Session
from typing import Generator
from ..core.config import settings
from ..models.user import User
from ..models.task import Task


# Create the database engine
engine = create_engine(
    settings.database_url,
    echo=settings.db_echo,  # Set to True to see SQL queries in logs
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,  # Recycle connections after 5 minutes
)


def get_session() -> Generator[Session, None, None]:
    """Dependency to get database session."""
    with Session(engine) as session:
        yield session


def create_db_and_tables():
    """Create database tables."""
    User.metadata.create_all(engine)
    Task.metadata.create_all(engine)