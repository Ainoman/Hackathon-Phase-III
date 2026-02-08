import pytest
from datetime import datetime, timezone
from unittest.mock import Mock, patch, MagicMock
from sqlmodel import Session, select
from models import Task
from server import (
    add_task_handler,
    list_tasks_handler,
    complete_task_handler,
    delete_task_handler,
    update_task_handler
)
from fastapi import HTTPException


def test_add_task_success():
    """Test successful task addition."""
    user_id = "test_user"
    title = "Test task"
    description = "Test description"

    # Mock the database session
    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create a mock task with ID
        mock_task = Task(
            id=1,
            user_id=user_id,
            title=title,
            description=description,
            completed=False,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc)
        )
        mock_session.add.return_value = None
        mock_session.commit.return_value = None
        mock_session.refresh.return_value = None
        # Set the id after refresh
        mock_session.refresh.side_effect = lambda obj: setattr(obj, 'id', 1) if hasattr(obj, 'id') else None

        result = add_task_handler(user_id, title, description)

        assert result["status"] == "created"
        assert result["title"] == title
        # Since we can't control the ID in the mock, we'll just check it exists
        assert "task_id" in result
        mock_session.add.assert_called_once()


def test_add_task_missing_title():
    """Test add_task raises exception when title is missing."""
    with pytest.raises(HTTPException) as exc_info:
        add_task_handler("test_user", "", "description")

    assert exc_info.value.status_code == 400
    assert "Title is required" in str(exc_info.value.detail)


def test_add_task_title_too_long():
    """Test add_task raises exception when title is too long."""
    with pytest.raises(HTTPException) as exc_info:
        add_task_handler("test_user", "t" * 201, "description")

    assert exc_info.value.status_code == 400
    assert "Title must be 1-200 characters" in str(exc_info.value.detail)


def test_add_task_description_too_long():
    """Test add_task raises exception when description is too long."""
    with pytest.raises(HTTPException) as exc_info:
        add_task_handler("test_user", "valid title", "d" * 1001)

    assert exc_info.value.status_code == 400
    assert "Description must be max 1000 characters" in str(exc_info.value.detail)


def test_list_tasks_all():
    """Test listing all tasks for a user."""
    user_id = "test_user"

    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create mock tasks
        mock_tasks = [
            Task(id=1, user_id=user_id, title="Task 1", completed=False, created_at=datetime.now(timezone.utc)),
            Task(id=2, user_id=user_id, title="Task 2", completed=True, created_at=datetime.now(timezone.utc))
        ]

        # Mock the select query execution
        mock_select_result = Mock()
        mock_select_result.all.return_value = mock_tasks
        mock_session.exec.return_value = mock_select_result

        result = list_tasks_handler(user_id, "all")

        assert len(result) == 2
        assert result[0]["title"] == "Task 1"


def test_list_tasks_pending():
    """Test listing only pending tasks for a user."""
    user_id = "test_user"

    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create mock pending tasks
        mock_tasks = [
            Task(id=1, user_id=user_id, title="Pending Task", completed=False, created_at=datetime.now(timezone.utc))
        ]

        # Mock the select query execution
        mock_select_result = Mock()
        mock_select_result.all.return_value = mock_tasks
        mock_session.exec.return_value = mock_select_result

        result = list_tasks_handler(user_id, "pending")

        assert len(result) == 1
        assert result[0]["completed"] is False


def test_list_tasks_completed():
    """Test listing only completed tasks for a user."""
    user_id = "test_user"

    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create mock completed tasks
        mock_tasks = [
            Task(id=1, user_id=user_id, title="Completed Task", completed=True, created_at=datetime.now(timezone.utc))
        ]

        # Mock the select query execution
        mock_select_result = Mock()
        mock_select_result.all.return_value = mock_tasks
        mock_session.exec.return_value = mock_select_result

        result = list_tasks_handler(user_id, "completed")

        assert len(result) == 1
        assert result[0]["completed"] is True


def test_complete_task_success():
    """Test successfully completing a task."""
    user_id = "test_user"
    task_id = 1

    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create a mock task
        mock_task = Task(
            id=task_id,
            user_id=user_id,
            title="Test Task",
            completed=False,
            created_at=datetime.now(timezone.utc)
        )

        # Mock the select query execution
        mock_select_result = Mock()
        mock_select_result.first.return_value = mock_task
        mock_session.exec.return_value = mock_select_result

        result = complete_task_handler(user_id, task_id)

        assert result["status"] == "completed"
        assert result["task_id"] == task_id
        assert mock_task.completed is True
        mock_session.commit.assert_called_once()


def test_complete_task_not_found():
    """Test complete_task raises exception when task is not found."""
    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Mock the select query execution to return None (not found)
        mock_select_result = Mock()
        mock_select_result.first.return_value = None
        mock_session.exec.return_value = mock_select_result

        with pytest.raises(HTTPException) as exc_info:
            complete_task_handler("test_user", 999)

        assert exc_info.value.status_code == 404
        assert "Task not found" in str(exc_info.value.detail)


def test_delete_task_success():
    """Test successfully deleting a task."""
    user_id = "test_user"
    task_id = 1
    title = "Test Task"

    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create a mock task
        mock_task = Task(
            id=task_id,
            user_id=user_id,
            title=title,
            completed=False,
            created_at=datetime.now(timezone.utc)
        )

        # Mock the select query execution
        mock_select_result = Mock()
        mock_select_result.first.return_value = mock_task
        mock_session.exec.return_value = mock_select_result

        result = delete_task_handler(user_id, task_id)

        assert result["status"] == "deleted"
        assert result["task_id"] == task_id
        assert result["title"] == title
        mock_session.delete.assert_called_once_with(mock_task)
        mock_session.commit.assert_called_once()


def test_delete_task_not_found():
    """Test delete_task raises exception when task is not found."""
    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Mock the select query execution to return None (not found)
        mock_select_result = Mock()
        mock_select_result.first.return_value = None
        mock_session.exec.return_value = mock_select_result

        with pytest.raises(HTTPException) as exc_info:
            delete_task_handler("test_user", 999)

        assert exc_info.value.status_code == 404
        assert "Task not found" in str(exc_info.value.detail)


def test_update_task_success():
    """Test successfully updating a task."""
    user_id = "test_user"
    task_id = 1
    new_title = "Updated Task"
    new_description = "Updated Description"

    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Create a mock task
        mock_task = Task(
            id=task_id,
            user_id=user_id,
            title="Original Task",
            description="Original Description",
            completed=False,
            created_at=datetime.now(timezone.utc)
        )

        # Mock the select query execution
        mock_select_result = Mock()
        mock_select_result.first.return_value = mock_task
        mock_session.exec.return_value = mock_select_result

        result = update_task_handler(user_id, task_id, new_title, new_description)

        assert result["status"] == "updated"
        assert result["task_id"] == task_id
        assert result["title"] == new_title
        assert mock_task.title == new_title
        assert mock_task.description == new_description
        mock_session.commit.assert_called_once()


def test_update_task_no_fields_provided():
    """Test update_task raises exception when no fields are provided."""
    with pytest.raises(HTTPException) as exc_info:
        update_task_handler("test_user", 1, None, None)

    assert exc_info.value.status_code == 400
    assert "at least one of title or description must be provided" in str(exc_info.value.detail).lower()


def test_update_task_title_too_long():
    """Test update_task raises exception when title is too long."""
    with pytest.raises(HTTPException) as exc_info:
        update_task_handler("test_user", 1, "t" * 201, "description")

    assert exc_info.value.status_code == 400
    assert "Title must be 1-200 characters" in str(exc_info.value.detail)


def test_update_task_description_too_long():
    """Test update_task raises exception when description is too long."""
    with pytest.raises(HTTPException) as exc_info:
        update_task_handler("test_user", 1, "valid title", "d" * 1001)

    assert exc_info.value.status_code == 400
    assert "Description must be max 1000 characters or less" in str(exc_info.value.detail)


def test_update_task_not_found():
    """Test update_task raises exception when task is not found."""
    with patch('server.Session') as mock_session_class:
        mock_session = Mock()
        mock_session_class.return_value.__enter__.return_value = mock_session

        # Mock the select query execution to return None (not found)
        mock_select_result = Mock()
        mock_select_result.first.return_value = None
        mock_session.exec.return_value = mock_select_result

        with pytest.raises(HTTPException) as exc_info:
            update_task_handler("test_user", 999, "new title", "new description")

        assert exc_info.value.status_code == 404
        assert "Task not found" in str(exc_info.value.detail)