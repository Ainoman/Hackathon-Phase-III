from sqlmodel import create_engine
from sqlalchemy.pool import QueuePool
import os

# Get database URL from environment, default to SQLite for testing
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./task_agent.db")

# Create engine with connection pooling
engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
    pool_recycle=300,
    echo=False  # Set to True for SQL debugging
)

def get_engine():
    """Return the database engine instance"""
    return engine