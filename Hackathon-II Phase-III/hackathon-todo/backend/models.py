from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import uuid

if TYPE_CHECKING:
    from backend.models import User  # Forward reference for relationships


class Task(SQLModel, table=True):
    """
    Task model representing a user's task in the todo application.
    """
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="auth_user.id", nullable=False)
    title: str = Field(nullable=False, max_length=255)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

    # Relationship to user (if needed for joins)
    # user: Optional["User"] = Relationship(back_populates="tasks")


# Define the User model as referenced by Better Auth
# This is a simplified representation since Better Auth manages the actual table
class User(SQLModel, table=True):
    """
    User model representing the user in the todo application.
    Note: This is primarily for reference since Better Auth manages the actual users table.
    """
    __tablename__ = "auth_user"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, nullable=False, max_length=255)
    email_verified: bool = Field(default=False)
    name: Optional[str] = Field(default=None)
    image: Optional[str] = Field(default=None)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

    # Relationship to tasks (if needed for joins)
    # tasks: List["Task"] = Relationship(back_populates="user")