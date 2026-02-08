from sqlmodel import Session, select
from models import Task
from datetime import datetime
from typing import Optional
from fastapi import HTTPException


def add_task_handler(user_id: str, title: str, description: Optional[str] = None):
    """
    Create a new task for the user.

    Args:
        user_id: User ID creating the task
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)

    Returns:
        dict: Created task information
    """
    # Validate input
    if not title or len(title) == 0:
        raise HTTPException(status_code=400, detail="Title is required")

    if len(title) > 200:
        raise HTTPException(status_code=400, detail="Title must be 1-200 characters")

    if description and len(description) > 1000:
        raise HTTPException(status_code=400, detail="Description must be max 1000 characters")

    # Create task object
    task = Task(
        user_id=user_id,
        title=title,
        description=description,
        completed=False,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )

    # In a real implementation, we'd have access to the database session
    # For now, returning what would be created
    return {
        "task_id": getattr(task, 'id', 1),  # This would come from DB after insertion
        "status": "created",
        "title": task.title
    }


def list_tasks_handler(user_id: str, status: Optional[str] = "all"):
    """
    Retrieve tasks for the user, optionally filtered by completion status.

    Args:
        user_id: User ID whose tasks to retrieve
        status: Filter by status ('all', 'pending', 'completed')

    Returns:
        list: Array of task objects
    """
    # In a real implementation, we'd query the database
    # For now, returning mock data structure
    tasks = []

    # This would be implemented with a DB query like:
    # query = select(Task).where(Task.user_id == user_id)
    # if status == "pending":
    #     query = query.where(Task.completed == False)
    # elif status == "completed":
    #     query = query.where(Task.completed == True)
    # results = session.exec(query).all()

    # Mock response structure
    return [
        {
            "id": 1,
            "title": "Sample task",
            "description": "Sample description",
            "completed": False,
            "created_at": "2026-02-08T10:00:00Z"
        }
    ]


def complete_task_handler(user_id: str, task_id: int):
    """
    Mark a specific task as complete.

    Args:
        user_id: User ID who owns the task
        task_id: ID of task to mark complete

    Returns:
        dict: Completed task information
    """
    # In a real implementation, we'd query and update the database
    # For now, returning mock response

    # This would be implemented with:
    # task = session.exec(select(Task).where(
    #     Task.id == task_id,
    #     Task.user_id == user_id
    # )).first()
    #
    # if not task:
    #     raise HTTPException(status_code=404, detail="Task not found")
    #
    # task.completed = True
    # task.updated_at = datetime.utcnow()
    # session.add(task)
    # session.commit()

    return {
        "task_id": task_id,
        "status": "completed",
        "title": "Sample task"
    }


def delete_task_handler(user_id: str, task_id: int):
    """
    Remove a task from the user's list.

    Args:
        user_id: User ID who owns the task
        task_id: ID of task to delete

    Returns:
        dict: Deleted task information
    """
    # In a real implementation, we'd query and delete from the database
    # For now, returning mock response

    # This would be implemented with:
    # task = session.exec(select(Task).where(
    #     Task.id == task_id,
    #     Task.user_id == user_id
    # )).first()
    #
    # if not task:
    #     raise HTTPException(status_code=404, detail="Task not found")
    #
    # title = task.title
    # session.delete(task)
    # session.commit()

    return {
        "task_id": task_id,
        "status": "deleted",
        "title": "Sample task"
    }


def update_task_handler(user_id: str, task_id: int, title: Optional[str] = None, description: Optional[str] = None):
    """
    Modify a task's title and/or description.

    Args:
        user_id: User ID who owns the task
        task_id: ID of task to update
        title: New task title (1-200 characters if provided)
        description: New task description (max 1000 characters if provided)

    Returns:
        dict: Updated task information
    """
    # Validate input
    if title is None and description is None:
        raise HTTPException(status_code=400, detail="At least one of title or description must be provided")

    if title is not None:
        if len(title) == 0 or len(title) > 200:
            raise HTTPException(status_code=400, detail="Title must be 1-200 characters")

    if description is not None and len(description) > 1000:
        raise HTTPException(status_code=400, detail="Description must be max 1000 characters or less")

    # In a real implementation, we'd query and update the database
    # For now, returning mock response

    # This would be implemented with:
    # task = session.exec(select(Task).where(
    #     Task.id == task_id,
    #     Task.user_id == user_id
    # )).first()
    #
    # if not task:
    #     raise HTTPException(status_code=404, detail="Task not found")
    #
    # if title is not None:
    #     task.title = title
    # if description is not None:
    #     task.description = description
    # task.updated_at = datetime.utcnow()
    # session.add(task)
    # session.commit()

    updated_title = title if title is not None else "Sample task"

    return {
        "task_id": task_id,
        "status": "updated",
        "title": updated_title
    }