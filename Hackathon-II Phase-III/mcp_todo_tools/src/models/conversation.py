from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import uuid


def generate_uuid():
    return str(uuid.uuid4())


class SessionEntity(SQLModel, table=True):
    """
    Represents a conversation session between user and agent
    """
    session_id: str = Field(default_factory=generate_uuid, primary_key=True)
    user_id: str = Field(index=True)  # Foreign key to user
    context_data: Optional[dict] = Field(default={}, sa_column_kwargs={"nullable": True})  # JSON field for conversation history, preferences, temporary state
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime = Field(default=None, sa_column_kwargs={"nullable": True})


class InteractionEntity(SQLModel, table=True):
    """
    Represents a single interaction within a conversation session
    """
    interaction_id: str = Field(default_factory=generate_uuid, primary_key=True)
    session_id: str = Field(foreign_key="sessionentity.session_id", index=True)  # Foreign key to session
    user_input: str  # Raw user input
    intent: Optional[str] = Field(default=None, sa_column_kwargs={"nullable": True})  # Recognized intent category
    parameters: Optional[dict] = Field(default={}, sa_column_kwargs={"nullable": True})  # Extracted parameters as JSON
    response: Optional[str] = Field(default=None, sa_column_kwargs={"nullable": True})  # Generated response
    timestamp: datetime = Field(default_factory=datetime.utcnow)