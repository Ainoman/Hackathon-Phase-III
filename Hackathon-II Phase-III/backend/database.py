from sqlmodel import create_engine, Session
from typing import Generator
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get the database URL from environment
DATABASE_URL = os.getenv("NEON_DB_URL")

# Create the engine with the database URL
engine = create_engine(DATABASE_URL, echo=True)

def get_session() -> Generator[Session, None, None]:
    """
    Dependency to get a database session.

    Yields:
        Session: Database session instance
    """
    with Session(engine) as session:
        yield session