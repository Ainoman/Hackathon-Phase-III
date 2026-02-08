from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid


# Task Schemas
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class TaskToggleComplete(BaseModel):
    completed: bool


class Task(TaskBase):
    id: int
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# User Schemas (for reference - managed by Better Auth)
class UserBase(BaseModel):
    email: str
    name: Optional[str] = None


class User(UserBase):
    id: uuid.UUID
    email_verified: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# JWT Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None


# Response Schemas
class TaskListResponse(BaseModel):
    tasks: List[Task]


class ErrorResponse(BaseModel):
    detail: str


# API Response Models
class TaskCreationResponse(Task):
    pass


class TaskUpdateResponse(Task):
    pass


class TaskDeletionResponse(BaseModel):
    success: bool
    message: str