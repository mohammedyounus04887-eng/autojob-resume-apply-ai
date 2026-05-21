from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# This creates a local file named 'autojob.db' inside your backend folder
SQLALCHEMY_DATABASE_URL = "sqlite:///./autojob.db"

# Connect to the database (check_same_thread is needed for SQLite in FastAPI)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# This creates a database session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# All our database models will inherit from this Base class
Base = declarative_base()

# Dependency to get the DB session in our API routes later
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()