from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import models, schemas, and database modules
from backend.models import Task
from backend.schemas import (
    TaskCreate,
    TaskUpdate,
    TaskToggleComplete,
    Task as TaskSchema,
    TokenData,
    ErrorResponse
)
from backend.database import get_async_db
from backend.middleware.jwt_auth import get_current_user, validate_user_id_match
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from datetime import datetime
import uuid

# Initialize FastAPI app
app = FastAPI(
    title="Todo Application API",
    description="A full-featured todo application API with user authentication and task management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
allowed_origins_str = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000")
allowed_origins = [origin.strip() for origin in allowed_origins_str.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # expose_headers=["Access-Control-Allow-Origin"]
)


@app.get("/")
async def root():
    """Root endpoint for health check."""
    return {"message": "Todo Application API is running!"}


# Include routes for tasks
@app.post("/api/{user_id}/tasks", response_model=TaskSchema)
async def create_task(
    user_id: str,
    task: TaskCreate,
    current_user: TokenData = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_db)
):
    """
    Create a new task for the specified user.

    Args:
        user_id: ID of the user to create the task for
        task: Task creation data
        current_user: Currently authenticated user (from JWT)
        db: Database session

    Returns:
        Created task object

    Raises:
        HTTPException: If user ID doesn't match authenticated user
    """
    # Validate that the user_id in URL matches the authenticated user
    validate_user_id_match(user_id, current_user["user_id"])

    # Create task object with the authenticated user's ID
    db_task = Task(
        user_id=uuid.UUID(user_id),
        title=task.title,
        description=task.description,
        completed=task.completed or False
    )

    # Add to database
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)

    return db_task


@app.get("/api/{user_id}/tasks", response_model=List[TaskSchema])
async def get_tasks(
    user_id: str,
    current_user: TokenData = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_db)
):
    """
    Get all tasks for the specified user.

    Args:
        user_id: ID of the user whose tasks to retrieve
        current_user: Currently authenticated user (from JWT)
        db: Database session

    Returns:
        List of tasks for the user

    Raises:
        HTTPException: If user ID doesn't match authenticated user
    """
    # Validate that the user_id in URL matches the authenticated user
    validate_user_id_match(user_id, current_user["user_id"])

    # Query tasks for the specific user
    result = await db.execute(
        select(Task).where(Task.user_id == uuid.UUID(user_id))
    )
    tasks = result.scalars().all()

    return tasks


@app.get("/api/{user_id}/tasks/{task_id}", response_model=TaskSchema)
async def get_task(
    user_id: str,
    task_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_db)
):
    """
    Get a specific task for the specified user.

    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to retrieve
        current_user: Currently authenticated user (from JWT)
        db: Database session

    Returns:
        The requested task object

    Raises:
        HTTPException: If user ID doesn't match authenticated user or task not found
    """
    # Validate that the user_id in URL matches the authenticated user
    validate_user_id_match(user_id, current_user["user_id"])

    # Query the specific task for the user
    result = await db.execute(
        select(Task).where(Task.id == task_id).where(Task.user_id == uuid.UUID(user_id))
    )
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@app.put("/api/{user_id}/tasks/{task_id}", response_model=TaskSchema)
async def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdate,
    current_user: TokenData = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_db)
):
    """
    Update a specific task for the specified user.

    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to update
        task_update: Task update data
        current_user: Currently authenticated user (from JWT)
        db: Database session

    Returns:
        Updated task object

    Raises:
        HTTPException: If user ID doesn't match authenticated user or task not found
    """
    # Validate that the user_id in URL matches the authenticated user
    validate_user_id_match(user_id, current_user["user_id"])

    # Check if the task exists and belongs to the user
    result = await db.execute(
        select(Task).where(Task.id == task_id).where(Task.user_id == uuid.UUID(user_id))
    )
    db_task = result.scalar_one_or_none()

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Update the task fields that were provided
    update_data = task_update.dict(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()

    stmt = (
        update(Task)
        .where(Task.id == task_id)
        .values(**update_data)
    )

    await db.execute(stmt)
    await db.commit()

    # Refresh and return the updated task
    await db.refresh(db_task)
    return db_task


@app.delete("/api/{user_id}/tasks/{task_id}")
async def delete_task(
    user_id: str,
    task_id: int,
    current_user: TokenData = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_db)
):
    """
    Delete a specific task for the specified user.

    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to delete
        current_user: Currently authenticated user (from JWT)
        db: Database session

    Returns:
        Success message

    Raises:
        HTTPException: If user ID doesn't match authenticated user or task not found
    """
    # Validate that the user_id in URL matches the authenticated user
    validate_user_id_match(user_id, current_user["user_id"])

    # Check if the task exists and belongs to the user
    result = await db.execute(
        select(Task).where(Task.id == task_id).where(Task.user_id == uuid.UUID(user_id))
    )
    db_task = result.scalar_one_or_none()

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Delete the task
    stmt = delete(Task).where(Task.id == task_id)
    await db.execute(stmt)
    await db.commit()

    return {"success": True, "message": "Task deleted successfully"}


@app.patch("/api/{user_id}/tasks/{task_id}/complete", response_model=TaskSchema)
async def toggle_task_completion(
    user_id: str,
    task_id: int,
    completion_data: TaskToggleComplete,
    current_user: TokenData = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_db)
):
    """
    Toggle the completion status of a specific task for the specified user.

    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to update
        completion_data: Completion status data
        current_user: Currently authenticated user (from JWT)
        db: Database session

    Returns:
        Updated task object with new completion status

    Raises:
        HTTPException: If user ID doesn't match authenticated user or task not found
    """
    # Validate that the user_id in URL matches the authenticated user
    validate_user_id_match(user_id, current_user["user_id"])

    # Check if the task exists and belongs to the user
    result = await db.execute(
        select(Task).where(Task.id == task_id).where(Task.user_id == uuid.UUID(user_id))
    )
    db_task = result.scalar_one_or_none()

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Update the completion status
    stmt = (
        update(Task)
        .where(Task.id == task_id)
        .values(completed=completion_data.completed, updated_at=datetime.utcnow())
    )

    await db.execute(stmt)
    await db.commit()

    # Refresh and return the updated task
    await db.refresh(db_task)
    return db_task


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint to verify API is running."""
    return {"status": "healthy", "timestamp": datetime.utcnow()}


# Event handlers
@app.on_event("startup")
async def startup_event():
    """Handle startup events."""
    print("Starting up Todo Application API...")


@app.on_event("shutdown")
async def shutdown_event():
    """Handle shutdown events."""
    print("Shutting down Todo Application API...")