from sqlmodel import create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from typing import AsyncGenerator
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/todo_app")

# Sync engine and session for regular operations
sync_engine = create_engine(DATABASE_URL, echo=False)
SyncSessionLocal = sessionmaker(bind=sync_engine, class_=Session)

# Async engine and session for async operations
async_engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = sessionmaker(async_engine, class_=AsyncSession, expire_on_commit=False)


# Dependency for getting sync database session
def get_sync_db():
    db = SyncSessionLocal()
    try:
        return db
    finally:
        db.close()


# Dependency for getting async database session
async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session


# Function to create tables (for development/testing)
def create_tables():
    from backend.models import User, Task
    from sqlmodel import SQLModel

    # Create all tables
    SQLModel.metadata.create_all(sync_engine)


# Async function to create tables
async def create_tables_async():
    from backend.models import User, Task
    from sqlmodel import SQLModel

    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)