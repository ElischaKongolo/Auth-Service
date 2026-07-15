"""
Database engine and session setup.

Uses SQLite for local dev by default so this runs with zero extra setup.
Swap DATABASE_URL to a Postgres connection string when you're ready to
deploy — nothing else in this file needs to change.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./app.db"

# check_same_thread=False is only needed for SQLite; drop it for Postgres.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """FastAPI dependency: yields a DB session, always closes it after."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
