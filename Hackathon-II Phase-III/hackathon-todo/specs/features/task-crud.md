# Todo Application - Task CRUD Feature Spec

## Purpose
Define the Create, Read, Update, and Delete operations for tasks in the todo application.

## Functional Requirements

### 1. Create Task
- **Feature**: Allow authenticated users to create new tasks
- **Input**: Task title (required), description (optional), user_id (from JWT)
- **Output**: Created task object with ID and timestamps
- **Success Criteria**: Task is saved to database and returned with 201 status
- **Error Cases**:
  - Missing required fields → Return 400 error
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error

### 2. Read All Tasks
- **Feature**: Allow authenticated users to retrieve all their tasks
- **Input**: User_id (from JWT and URL)
- **Output**: Array of task objects for the authenticated user
- **Success Criteria**: Returns all tasks belonging to the user with 200 status
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error

### 3. Read Single Task
- **Feature**: Allow authenticated users to retrieve a specific task
- **Input**: User_id (from JWT and URL), task_id (from URL)
- **Output**: Single task object
- **Success Criteria**: Returns task if it belongs to the user with 200 status
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error
  - Task not found → Return 404 error
  - Task belongs to different user → Return 403 error

### 4. Update Task
- **Feature**: Allow authenticated users to update existing tasks
- **Input**: User_id (from JWT and URL), task_id (from URL), updated fields
- **Output**: Updated task object
- **Success Criteria**: Task is updated in database and returned with 200 status
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error
  - Task not found → Return 404 error
  - Task belongs to different user → Return 403 error

### 5. Delete Task
- **Feature**: Allow authenticated users to delete tasks
- **Input**: User_id (from JWT and URL), task_id (from URL)
- **Output**: Empty response with 204 status
- **Success Criteria**: Task is deleted from database with 204 status
- **Error Cases**:
  - Unauthorized user → Return 401 error
  - User ID mismatch → Return 403 error
  - Task not found → Return 404 error
  - Task belongs to different user → Return 403 error

## Technical Requirements

### 1. Database Operations
- Use SQLModel for all database operations
- Implement parameterized queries to prevent SQL injection
- Use transactions for complex operations
- Apply proper indexing for performance

### 2. Authentication & Authorization
- Verify JWT token on all requests
- Validate that JWT user_id matches URL user_id
- Ensure users can only access their own tasks
- Return appropriate HTTP status codes for errors

### 3. Data Validation
- Validate required fields before saving
- Sanitize user inputs to prevent XSS
- Implement proper type checking
- Return descriptive error messages

## API Contract

### Task Endpoints
- `POST /api/{user_id}/tasks` - Create task
- `GET /api/{user_id}/tasks` - Get all tasks for user
- `GET /api/{user_id}/tasks/{id}` - Get single task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task

### Request/Response Formats

#### Create Task Request
```
POST /api/{user_id}/tasks
{
  "title": "Task title",
  "description": "Task description (optional)",
  "completed": false
}
```

#### Create Task Response (201)
```
{
  "id": 1,
  "user_id": 123,
  "title": "Task title",
  "description": "Task description (optional)",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

#### Get Tasks Response (200)
```
[
  {
    "id": 1,
    "user_id": 123,
    "title": "Task title",
    "description": "Task description (optional)",
    "completed": false,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

## Business Logic

### 1. Task Ownership
- Each task is associated with a specific user via user_id
- Users can only perform operations on their own tasks
- User ID in JWT must match user ID in URL parameter

### 2. Data Integrity
- Task titles must be non-empty strings
- Created and updated timestamps are managed automatically
- Completed status defaults to false for new tasks

### 3. Performance Considerations
- Implement proper indexing on user_id and completed fields
- Use pagination for large task lists (future enhancement)
- Optimize queries to avoid N+1 problems

## Error Handling

### HTTP Status Codes
- 200: Successful GET, PUT requests
- 201: Successful POST request
- 204: Successful DELETE request
- 400: Bad request (validation errors)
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