from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TaskCreate(BaseModel):
    title: str  # required, 1-200 chars
    description: Optional[str] = None  # optional, max 1000 chars


class TaskUpdate(BaseModel):
    title: Optional[str] = None  # optional, 1-200 chars if provided
    description: Optional[str] = None  # optional, max 1000 chars if provided


class TaskResponse(BaseModel):
    id: int
    user_id: str
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime


class UserResponse(BaseModel):
    id: str
    email: str
    name: Optional[str]


class ErrorResponse(BaseModel):
    detail: str  # Error message
    status_code: int  # HTTP status code