"""Database engine, session factory, and the declarative Base.

Uses a local SQLite file for normal runs (no Docker needed). Tests swap in an
in-memory SQLite database via FastAPI's dependency override (see tests/conftest.py).
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

DATABASE_URL = "sqlite:///./inventory.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Base class for all ORM models."""


def get_db():
    """FastAPI dependency that yields a request-scoped DB session."""
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Create all tables. Importing the models registers them on Base.metadata."""
    from app.product import models  # noqa: F401  (ensures models are registered)

    Base.metadata.create_all(bind=engine)
