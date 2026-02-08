from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
from ..database import get_session
from ..models import Task, User
from ..schemas import TaskCreate, TaskUpdate, TaskResponse
from ..auth import get_current_user, verify_user_ownership
import os

router = APIRouter()

@router.get("/{user_id}/tasks", response_model=List[TaskResponse])
async def list_tasks(
    user_id: str,
    current_user: dict = Depends(get_current_user),
    status: Optional[str] = Query(None, description="Filter by completion status (all|pending|completed)"),
    sort: Optional[str] = Query(None, description="Sort order (created|title)"),
    session: Session = Depends(get_session)
):
    """
    List all tasks for authenticated user with optional filtering and sorting.

    Args:
        user_id: User ID in JWT token must match this value
        current_user: Current user info from JWT token
        status: Filter by completion status
        sort: Sort order
        session: Database session

    Returns:
        List of TaskResponse objects
    """
    try:
        # Verify user ownership
        verify_user_ownership(current_user["user_id"], user_id)

        # Build query
        query = select(Task).where(Task.user_id == user_id)

        # Apply status filter
        if status and status.lower() != "all":
            if status.lower() == "pending":
                query = query.where(Task.completed == False)
            elif status.lower() == "completed":
                query = query.where(Task.completed == True)

        # Apply sorting
        if sort:
            if sort.lower() == "title":
                query = query.order_by(Task.title)
            elif sort.lower() == "created":
                query = query.order_by(Task.created_at.desc())

        # Execute query
        tasks = session.exec(query).all()

        return tasks
    except HTTPException:
        # Re-raise HTTP exceptions (like 403 from verify_user_ownership)
        raise
    except Exception as e:
        # Log error and return 500 for unexpected errors
        from ..utils.logger import log_error
        log_error(e, "list_tasks")
        raise HTTPException(status_code=500, detail="Internal server error occurred while retrieving tasks")


@router.post("/{user_id}/tasks", response_model=TaskResponse, status_code=201)
async def create_task(
    user_id: str,
    task_create: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create new task for authenticated user.

    Args:
        user_id: User ID in JWT token must match this value
        task_create: Task creation data
        current_user: Current user info from JWT token
        session: Database session

    Returns:
        Created TaskResponse object
    """
    try:
        # Verify user ownership
        verify_user_ownership(current_user["user_id"], user_id)

        # Validate input
        if not task_create.title or len(task_create.title.strip()) == 0:
            raise HTTPException(status_code=400, detail="Title is required")

        if len(task_create.title) > 200:
            raise HTTPException(status_code=400, detail="Title must be 200 characters or less")

        if task_create.description and len(task_create.description) > 1000:
            raise HTTPException(status_code=400, detail="Description must be 1000 characters or less")

        # Create task
        task = Task(
            user_id=user_id,
            title=task_create.title,
            description=task_create.description,
            completed=False
        )

        session.add(task)
        session.commit()
        session.refresh(task)

        return task
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log error and return 500 for unexpected errors
        from ..utils.logger import log_error
        log_error(e, "create_task")
        raise HTTPException(status_code=500, detail="Internal server error occurred while creating task")


@router.get("/{user_id}/tasks/{task_id}", response_model=TaskResponse)
async def get_single_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get single task details.

    Args:
        user_id: User ID in JWT token must match this value
        task_id: ID of the task to retrieve
        current_user: Current user info from JWT token
        session: Database session

    Returns:
        TaskResponse object
    """
    try:
        # Verify user ownership
        verify_user_ownership(current_user["user_id"], user_id)

        # Get task
        task = session.get(Task, task_id)

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        if task.user_id != user_id:
            raise HTTPException(status_code=403, detail="You can only access your own resources")

        return task
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log error and return 500 for unexpected errors
        from ..utils.logger import log_error
        log_error(e, "get_single_task")
        raise HTTPException(status_code=500, detail="Internal server error occurred while retrieving task")


@router.put("/{user_id}/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update task with partial updates support.

    Args:
        user_id: User ID in JWT token must match this value
        task_id: ID of the task to update
        task_update: Task update data
        current_user: Current user info from JWT token
        session: Database session

    Returns:
        Updated TaskResponse object
    """
    try:
        # Verify user ownership
        verify_user_ownership(current_user["user_id"], user_id)

        # Get task
        task = session.get(Task, task_id)

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        if task.user_id != user_id:
            raise HTTPException(status_code=403, detail="You can only access your own resources")

        # Validate input
        if task_update.title is not None:
            if len(task_update.title) == 0:
                raise HTTPException(status_code=400, detail="Title cannot be empty")
            if len(task_update.title) > 200:
                raise HTTPException(status_code=400, detail="Title must be 200 characters or less")

        if task_update.description is not None and len(task_update.description) > 1000:
            raise HTTPException(status_code=400, detail="Description must be 1000 characters or less")

        # Update task
        if task_update.title is not None:
            task.title = task_update.title
        if task_update.description is not None:
            task.description = task_update.description

        task.updated_at = datetime.utcnow()  # Update timestamp

        session.add(task)
        session.commit()
        session.refresh(task)

        return task
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log error and return 500 for unexpected errors
        from ..utils.logger import log_error
        log_error(e, "update_task")
        raise HTTPException(status_code=500, detail="Internal server error occurred while updating task")


@router.delete("/{user_id}/tasks/{task_id}", status_code=204)
async def delete_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Delete task.

    Args:
        user_id: User ID in JWT token must match this value
        task_id: ID of the task to delete
        current_user: Current user info from JWT token
        session: Database session
    """
    try:
        # Verify user ownership
        verify_user_ownership(current_user["user_id"], user_id)

        # Get task
        task = session.get(Task, task_id)

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        if task.user_id != user_id:
            raise HTTPException(status_code=403, detail="You can only access your own resources")

        # Delete task
        session.delete(task)
        session.commit()
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log error and return 500 for unexpected errors
        from ..utils.logger import log_error
        log_error(e, "delete_task")
        raise HTTPException(status_code=500, detail="Internal server error occurred while deleting task")


@router.patch("/{user_id}/tasks/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    user_id: str,
    task_id: int,
    completed_data: dict,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Toggle task completion.

    Args:
        user_id: User ID in JWT token must match this value
        task_id: ID of the task to update
        completed_data: Dictionary with completed boolean value
        current_user: Current user info from JWT token
        session: Database session

    Returns:
        Updated TaskResponse object
    """
    try:
        # Verify user ownership
        verify_user_ownership(current_user["user_id"], user_id)

        # Get task
        task = session.get(Task, task_id)

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        if task.user_id != user_id:
            raise HTTPException(status_code=403, detail="You can only access your own resources")

        # Validate input
        if "completed" not in completed_data:
            raise HTTPException(status_code=400, detail="Request must include 'completed' field")

        # Update completion status
        task.completed = completed_data["completed"]
        task.updated_at = datetime.utcnow()  # Update timestamp

        session.add(task)
        session.commit()
        session.refresh(task)

        return task
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log error and return 500 for unexpected errors
        from ..utils.logger import log_error
        log_error(e, "toggle_task_completion")
        raise HTTPException(status_code=500, detail="Internal server error occurred while updating task completion")