from mcp import server
from sqlmodel import create_engine, Session, select
from models import Task
from datetime import datetime
from typing import Optional
from fastapi import HTTPException
import os


# Initialize database engine
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")  # Default to SQLite for testing
engine = create_engine(DATABASE_URL)


def get_db_session():
    """Get database session."""
    with Session(engine) as session:
        yield session


def add_task_handler(user_id: str, title: str, description: Optional[str] = None):
    """
    Create a new task for the user with database integration.

    Args:
        user_id: User ID creating the task (required)
        title: Task title (1-200 characters) (required)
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

    # Add to database
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)  # Refresh to get the ID after insertion

        return {
            "task_id": task.id,
            "status": "created",
            "title": task.title
        }


def list_tasks_handler(user_id: str, status: Optional[str] = "all"):
    """
    Retrieve tasks for the user, optionally filtered by completion status with database integration.

    Args:
        user_id: User ID whose tasks to retrieve (required)
        status: Filter by status ('all', 'pending', 'completed') (optional, default: 'all')

    Returns:
        list: Array of task objects
    """
    with Session(engine) as session:
        # Build query
        query = select(Task).where(Task.user_id == user_id)

        if status == "pending":
            query = query.where(Task.completed == False)
        elif status == "completed":
            query = query.where(Task.completed == True)
        elif status != "all":
            # Invalid status - ignore and return all
            pass

        results = session.exec(query.order_by(Task.created_at.desc())).all()

        # Format results
        tasks = []
        for task in results:
            tasks.append({
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "created_at": task.created_at.isoformat() if task.created_at else None
            })

        return tasks


def complete_task_handler(user_id: str, task_id: int):
    """
    Mark a specific task as complete with database integration.

    Args:
        user_id: User ID who owns the task (required)
        task_id: ID of task to mark complete (required)

    Returns:
        dict: Completed task information
    """
    with Session(engine) as session:
        # Find the task owned by the user
        task = session.exec(
            select(Task).where(
                Task.id == task_id,
                Task.user_id == user_id
            )
        ).first()

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        # Update task as completed
        task.completed = True
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()

        return {
            "task_id": task.id,
            "status": "completed",
            "title": task.title
        }


def delete_task_handler(user_id: str, task_id: int):
    """
    Remove a task from the user's list with database integration.

    Args:
        user_id: User ID who owns the task (required)
        task_id: ID of task to delete (required)

    Returns:
        dict: Deleted task information
    """
    with Session(engine) as session:
        # Find the task owned by the user
        task = session.exec(
            select(Task).where(
                Task.id == task_id,
                Task.user_id == user_id
            )
        ).first()

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        # Store title before deletion
        title = task.title

        # Delete the task
        session.delete(task)
        session.commit()

        return {
            "task_id": task_id,
            "status": "deleted",
            "title": title
        }


def update_task_handler(user_id: str, task_id: int, title: Optional[str] = None, description: Optional[str] = None):
    """
    Modify a task's title and/or description with database integration.

    Args:
        user_id: User ID who owns the task (required)
        task_id: ID of task to update (required)
        title: New task title (1-200 characters) (optional)
        description: New task description (max 1000 characters) (optional)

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

    with Session(engine) as session:
        # Find the task owned by the user
        task = session.exec(
            select(Task).where(
                Task.id == task_id,
                Task.user_id == user_id
            )
        ).first()

        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        # Update fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        task.updated_at = datetime.utcnow()

        session.add(task)
        session.commit()
        session.refresh(task)

        return {
            "task_id": task.id,
            "status": "updated",
            "title": task.title
        }


def register_mcp_tools():
    """Register all MCP tools with the server."""
    # Create server instance
    mcp_server = server.Server("todo-mcp-server")

    # Define the tools using the proper MCP server registration with decorators
    @mcp_server.call_tool(validate_input=True)
    async def add_task(
        user_id: str,
        title: str,
        description: Optional[str] = None
    ) -> dict:
        """
        Create a new task for the user

        Args:
            user_id: User ID creating the task (required)
            title: Task title (1-200 characters) (required)
            description: Optional task description (max 1000 characters)

        Returns:
            dict: Created task information
        """
        # Call the handler function
        return add_task_handler(user_id, title, description)

    add_task.__annotations__["__input_schema__"] = {
        "type": "object",
        "properties": {
            "user_id": {"type": "string", "description": "User ID"},
            "title": {"type": "string", "description": "Task title", "minLength": 1, "maxLength": 200},
            "description": {"type": "string", "description": "Task description", "maxLength": 1000}
        },
        "required": ["user_id", "title"]
    }

    @mcp_server.call_tool(validate_input=True)
    async def list_tasks(
        user_id: str,
        status: Optional[str] = "all"
    ) -> list:
        """
        Retrieve tasks for the user, optionally filtered by completion status

        Args:
            user_id: User ID whose tasks to retrieve (required)
            status: Filter by status ('all', 'pending', 'completed') (optional, default: 'all')

        Returns:
            list: Array of task objects
        """
        # Call the handler function
        return list_tasks_handler(user_id, status)

    list_tasks.__annotations__["__input_schema__"] = {
        "type": "object",
        "properties": {
            "user_id": {"type": "string", "description": "User ID"},
            "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter by completion status"}
        },
        "required": ["user_id"]
    }

    @mcp_server.call_tool(validate_input=True)
    async def complete_task(
        user_id: str,
        task_id: int
    ) -> dict:
        """
        Mark a specific task as complete

        Args:
            user_id: User ID who owns the task (required)
            task_id: ID of task to mark complete (required)

        Returns:
            dict: Completed task information
        """
        # Call the handler function
        return complete_task_handler(user_id, task_id)

    complete_task.__annotations__["__input_schema__"] = {
        "type": "object",
        "properties": {
            "user_id": {"type": "string", "description": "User ID"},
            "task_id": {"type": "integer", "description": "ID of task to mark complete"}
        },
        "required": ["user_id", "task_id"]
    }

    @mcp_server.call_tool(validate_input=True)
    async def delete_task(
        user_id: str,
        task_id: int
    ) -> dict:
        """
        Remove a task from the user's list

        Args:
            user_id: User ID who owns the task (required)
            task_id: ID of task to delete (required)

        Returns:
            dict: Deleted task information
        """
        # Call the handler function
        return delete_task_handler(user_id, task_id)

    delete_task.__annotations__["__input_schema__"] = {
        "type": "object",
        "properties": {
            "user_id": {"type": "string", "description": "User ID"},
            "task_id": {"type": "integer", "description": "ID of task to delete"}
        },
        "required": ["user_id", "task_id"]
    }

    @mcp_server.call_tool(validate_input=True)
    async def update_task(
        user_id: str,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> dict:
        """
        Modify a task's title and/or description

        Args:
            user_id: User ID who owns the task (required)
            task_id: ID of task to update (required)
            title: New task title (1-200 characters) (optional)
            description: New task description (max 1000 characters) (optional)

        Returns:
            dict: Updated task information
        """
        # Call the handler function
        return update_task_handler(user_id, task_id, title, description)

    update_task.__annotations__["__input_schema__"] = {
        "type": "object",
        "properties": {
            "user_id": {"type": "string", "description": "User ID"},
            "task_id": {"type": "integer", "description": "ID of task to update"},
            "title": {"type": "string", "description": "New task title", "minLength": 1, "maxLength": 200},
            "description": {"type": "string", "description": "New task description", "maxLength": 1000}
        },
        "required": ["user_id", "task_id"],
        "anyOf": [
            {"required": ["title"]},
            {"required": ["description"]}
        ]
    }

    return mcp_server


if __name__ == "__main__":
    mcp_server = register_mcp_tools()
    # Start the server (implementation depends on MCP server specifics)
    print("MCP Todo Tools Server initialized")