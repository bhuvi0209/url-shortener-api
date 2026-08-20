from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.database import Base
 
 
class URL(Base):
    """
    This class = one table in the database, called 'urls'.
    Each attribute below = one column.
 
    Example row once we start using it:
    | id | short_code | original_url              | created_at          |
    |----|------------|----------------------------|----------------------|
    | 1  | aZ9kD1     | https://example.com/long   | 2026-08-20 10:00:00 |
    """
    __tablename__ = "urls"
 
    id = Column(Integer, primary_key=True, index=True)
    short_code = Column(String, unique=True, index=True, nullable=False)
    original_url = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())