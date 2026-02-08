# MCP Todo Tools

This project implements five stateless Model Context Protocol (MCP) tools for task management operations. All tools interact with the database via SQLModel and verify user ownership before any operation.

## Tool Specifications

### 1. add_task
Create a new task for the user.

**Parameters:**
- `user_id`: User ID (required)
- `title`: Task title (1-200 characters) (required)
- `description`: Task description (max 1000 characters) (optional)

**Returns:**
```json
{
  "task_id": 15,
  "status": "created",
  "title": "Buy groceries"
}
```

### 2. list_tasks
Retrieve tasks for the user, optionally filtered by completion status.

**Parameters:**
- `user_id`: User ID (required)
- `status`: Filter by status ('all', 'pending', 'completed') (optional, default: 'all')

**Returns:**
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "created_at": "2026-02-01T10:00:00Z"
  }
]
```

### 3. complete_task
Mark a specific task as complete.

**Parameters:**
- `user_id`: User ID (required)
- `task_id`: Task ID (required)

**Returns:**
```json
{
  "task_id": 3,
  "status": "completed",
  "title": "Call mom"
}
```

### 4. delete_task
Remove a task from the user's list.

**Parameters:**
- `user_id`: User ID (required)
- `task_id`: Task ID (required)

**Returns:**
```json
{
  "task_id": 2,
  "status": "deleted",
  "title": "Old task"
}
```

### 5. update_task
Modify a task's title and/or description.

**Parameters:**
- `user_id`: User ID (required)
- `task_id`: Task ID (required)
- `title`: New task title (1-200 characters) (optional)
- `description`: New task description (max 1000 characters) (optional)

**Returns:**
```json
{
  "task_id": 1,
  "status": "updated",
  "title": "Buy groceries and fruits"
}
```

## Security Features

- Every tool requires `user_id` parameter
- Tools verify user owns the resource before operations
- SQL injection prevented through SQLModel ORM
- User A cannot modify User B's tasks

## Error Handling

- Title missing or empty → 400 Bad Request
- Title > 200 characters → 400 Bad Request
- Description > 1000 characters → 400 Bad Request
- Task not found → 404 Not Found
- Task belongs to different user → 403 Forbidden
- Database error → 500 Internal Server Error

## Running Tests

```bash
pytest mcp_todo_tools/test_handlers.py
```

## Architecture

- **Stateless Design**: Tools are pure functions with no class instance state
- **Database Integration**: Uses SQLModel ORM for safe database operations
- **User Verification**: All operations verify user ownership of resources
- **Error Handling**: Comprehensive HTTPException-based error handling