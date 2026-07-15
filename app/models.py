from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    # Never store the raw password — only the bcrypt hash.
    hashed_password = Column(String, nullable=False)
    # Lets us demonstrate an honest 403 (authenticated but not allowed)
    # separately from a 401 (not authenticated at all).
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
