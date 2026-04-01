import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://fastapi_user:password@postgres:5432/fastapi_db"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
    connect_args={"connect_timeout": 10},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# SQLAlchemy 2.0 : utiliser DeclarativeBase
class Base(DeclarativeBase):
    pass

def get_db():
    """Dépendance FastAPI pour session DB."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
