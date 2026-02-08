# Todo Application - Task Completion Feature Spec

## Purpose
Define the functionality for toggling task completion status in the todo application.

## Functional Requirements

### 1. Toggle Task Completion
- **Feature**: Allow authenticated users to mark tasks as complete/incomplete
- **Input**: User_id (from JWT and URL), task_id (from URL), completion status
- **Output**: Updated task object with new completion status
- **Success Criteria**: Task completion status is updated in database and returned with 200 status
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error
  - Task not found → Return 404 error
  - Task belongs to different user → Return 403 error

### 2. Bulk Task Completion
- **Feature**: Allow authenticated users to mark multiple tasks as complete/incomplete
- **Input**: User_id (from JWT and URL), array of task_ids, completion status
- **Output**: Array of updated task objects
- **Success Criteria**: All specified tasks have their completion status updated
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error
  - Some tasks don't exist → Return 404 error for those tasks
  - Some tasks belong to different user → Return 403 error

### 3. Filter Completed Tasks
- **Feature**: Allow users to filter tasks by completion status
- **Input**: User_id (from JWT and URL), filter parameter (completed=true/false)
- **Output**: Array of tasks matching the filter
- **Success Criteria**: Returns only tasks with the specified completion status
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error

## Technical Requirements

### 1. Database Operations
- Update completed field in tasks table
- Use efficient boolean field operations
- Maintain updated_at timestamp when completion status changes

### 2. API Design
- Support both PUT and PATCH methods for completion updates
- Implement query parameters for filtering by completion status
- Ensure atomic operations for bulk updates

### 3. User Interface
- Checkbox to toggle completion status
- Visual indication of completed tasks (strikethrough, color change)
- Option to show/hide completed tasks

## API Contract

### Completion Endpoints
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion status
- `PUT /api/{user_id}/tasks/{id}/complete` - Set specific completion status
- `GET /api/{user_id}/tasks?completed=true` - Get completed tasks
- `GET /api/{user_id}/tasks?completed=false` - Get incomplete tasks

### Request/Response Formats

#### Toggle Completion Request
```
PATCH /api/{user_id}/tasks/{id}/complete
{
  "completed": true
}
```

#### Toggle Completion Response (200)
```
{
  "id": 1,
  "user_id": 123,
  "title": "Task title",
  "description": "Task description (optional)",
  "completed": true,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

#### Filter Tasks by Completion Request
```
GET /api/{user_id}/tasks?completed=true
```

#### Filter Tasks by Completion Response (200)
```
[
  {
    "id": 1,
    "user_id": 123,
    "title": "Completed Task",
    "description": "This task is completed",
    "completed": true,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

## Business Logic

### 1. Completion State Management
- Toggle completion status from false to true or true to false
- Maintain original creation timestamp when toggling
- Update the updated_at timestamp when completion status changes

### 2. Task Visibility
- Option to show all tasks regardless of completion status
- Option to show only incomplete tasks
- Option to show only completed tasks

### 3. Statistics
- Count total tasks
- Count completed tasks
- Calculate completion percentage

## UI Requirements

### 1. Task Item Component
- Checkbox to indicate completion status
- Visual styling for completed tasks (e.g., strikethrough text)
- Clickable area around checkbox for better UX

### 2. Filter Controls
- Buttons/switches to show all/completed/incomplete tasks
- Clear visual indication of active filter
- Default to showing all tasks

### 3. Bulk Actions
- Select multiple tasks for completion/uncompletion
- Confirmation for bulk operations
- Progress indicator for bulk updates

## Performance Considerations

### 1. Database Indexing
- Index the completed field for faster filtering
- Composite index on user_id and completed for efficient queries

### 2. Client-Side Optimization
- Optimistic UI updates for better responsiveness
- Debounce rapid completion toggles
- Batch updates when possible

## Error Handling

### HTTP Status Codes
- 200: Successful completion status update
- 400: Bad request (invalid completion status)
- 401: Unauthorized (missing or invalid JWT)
- 403: Forbidden (user ID mismatch or access violation)
- 404: Not found (task doesn't exist)
- 500: Internal server error

### Error Response Format
```
{
  "detail": "Descriptive error message"
}
```