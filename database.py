import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
 
# DATABASE_URL tells SQLAlchemy which database to connect to.
# For PostgreSQL it would look like:
#   postgresql://username:password@localhost:5432/urlshortener
#
# We default to SQLite (a single local file, zero setup) so you can
# run this immediately. Swap the env var when you have Postgres ready.
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:admin@localhost:5432/urlshortener")
 
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
 
engine = create_engine(DATABASE_URL, connect_args=connect_args)
 
# SessionLocal is a factory that creates new database "conversations" (sessions)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
 
# Base is the parent class our table models will inherit from
Base = declarative_base()
 
 
def get_db():
    """
    This function hands a database session to each request that needs one,
    and makes sure it's closed afterward — even if something goes wrong.
    FastAPI calls this automatically via 'Depends(get_db)'.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()