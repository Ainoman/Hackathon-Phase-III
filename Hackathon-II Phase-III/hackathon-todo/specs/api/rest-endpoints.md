# Todo Application - REST API Endpoints Spec

## Purpose
Define all REST API endpoints for the todo application with detailed request/response specifications.

## Base URL
- Production: `https://api.todoapp.com`
- Development: `http://localhost:8000`

## Authentication
All endpoints except authentication endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <JWT_TOKEN>
```

## Common HTTP Status Codes
- 200: Success (GET, PUT, PATCH)
- 201: Created (POST)
- 204: No Content (DELETE)
- 400: Bad Request (validation errors)
- 401: Unauthorized (invalid/missing JWT)
- 403: Forbidden (user ID mismatch, insufficient permissions)
- 404: Not Found (resource doesn't exist)
- 422: Unprocessable Entity (validation errors in FastAPI)
- 500: Internal Server Error

## API Endpoints

### Authentication Endpoints (handled by Better Auth)
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login existing user
- `POST /api/auth/logout` - Logout user
- `POST /api/auth/me` - Get current user info

### Task Management Endpoints

#### Create Task
- **Endpoint**: `POST /api/{user_id}/tasks`
- **Description**: Create a new task for the specified user
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
  - `Content-Type: application/json`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
- **Request Body**:
```json
{
  "title": "Task title (required, string, max 255 chars)",
  "description": "Task description (optional, string, max 1000 chars)",
  "completed": "Boolean indicating completion status (optional, default false)"
}
```
- **Success Response (201)**:
```json
{
  "id": "Integer task ID",
  "user_id": "Integer user ID",
  "title": "Task title",
  "description": "Task description or null",
  "completed": "Boolean completion status",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```
- **Error Responses**:
  - 400: Invalid request body
  - 401: Unauthorized access
  - 403: User ID mismatch
  - 422: Validation error

#### Get All Tasks
- **Endpoint**: `GET /api/{user_id}/tasks`
- **Description**: Retrieve all tasks for the specified user
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
- **Query Parameters**:
  - `completed` (optional): Filter by completion status (true/false)
  - `limit` (optional): Number of tasks to return (default: 50, max: 100)
  - `offset` (optional): Number of tasks to skip (for pagination)
- **Success Response (200)**:
```json
[
  {
    "id": "Integer task ID",
    "user_id": "Integer user ID",
    "title": "Task title",
    "description": "Task description or null",
    "completed": "Boolean completion status",
    "created_at": "ISO 8601 datetime string",
    "updated_at": "ISO 8601 datetime string"
  }
]
```
- **Error Responses**:
  - 401: Unauthorized access
  - 403: User ID mismatch

#### Get Single Task
- **Endpoint**: `GET /api/{user_id}/tasks/{task_id}`
- **Description**: Retrieve a specific task for the specified user
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
  - `task_id`: Task ID to retrieve
- **Success Response (200)**:
```json
{
  "id": "Integer task ID",
  "user_id": "Integer user ID",
  "title": "Task title",
  "description": "Task description or null",
  "completed": "Boolean completion status",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```
- **Error Responses**:
  - 401: Unauthorized access
  - 403: User ID mismatch or task doesn't belong to user
  - 404: Task not found

#### Update Task
- **Endpoint**: `PUT /api/{user_id}/tasks/{task_id}`
- **Description**: Update an existing task for the specified user
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
  - `Content-Type: application/json`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
  - `task_id`: Task ID to update
- **Request Body**:
```json
{
  "title": "Task title (required, string, max 255 chars)",
  "description": "Task description (optional, string, max 1000 chars)",
  "completed": "Boolean indicating completion status (optional)"
}
```
- **Success Response (200)**:
```json
{
  "id": "Integer task ID",
  "user_id": "Integer user ID",
  "title": "Updated task title",
  "description": "Updated task description or null",
  "completed": "Updated completion status",
  "created_at": "Original creation datetime",
  "updated_at": "Last updated datetime"
}
```
- **Error Responses**:
  - 400: Invalid request body
  - 401: Unauthorized access
  - 403: User ID mismatch or task doesn't belong to user
  - 404: Task not found
  - 422: Validation error

#### Partial Update Task
- **Endpoint**: `PATCH /api/{user_id}/tasks/{task_id}`
- **Description**: Partially update an existing task for the specified user
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
  - `Content-Type: application/json`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
  - `task_id`: Task ID to update
- **Request Body** (any combination of):
```json
{
  "title": "Optional task title update",
  "description": "Optional task description update",
  "completed": "Optional completion status update"
}
```
- **Success Response (200)**:
```json
{
  "id": "Integer task ID",
  "user_id": "Integer user ID",
  "title": "Updated task title",
  "description": "Updated task description or null",
  "completed": "Updated completion status",
  "created_at": "Original creation datetime",
  "updated_at": "Last updated datetime"
}
```
- **Error Responses**:
  - 400: Invalid request body
  - 401: Unauthorized access
  - 403: User ID mismatch or task doesn't belong to user
  - 404: Task not found
  - 422: Validation error

#### Toggle Task Completion
- **Endpoint**: `PATCH /api/{user_id}/tasks/{task_id}/complete`
- **Description**: Toggle the completion status of a task
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
  - `Content-Type: application/json`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
  - `task_id`: Task ID to update
- **Request Body**:
```json
{
  "completed": "Boolean new completion status"
}
```
- **Success Response (200)**:
```json
{
  "id": "Integer task ID",
  "user_id": "Integer user ID",
  "title": "Task title",
  "description": "Task description or null",
  "completed": "New completion status",
  "created_at": "Original creation datetime",
  "updated_at": "Last updated datetime"
}
```
- **Error Responses**:
  - 400: Invalid request body
  - 401: Unauthorized access
  - 403: User ID mismatch or task doesn't belong to user
  - 404: Task not found
  - 422: Validation error

#### Delete Task
- **Endpoint**: `DELETE /api/{user_id}/tasks/{task_id}`
- **Description**: Delete a specific task for the specified user
- **Headers**:
  - `Authorization: Bearer <JWT_TOKEN>`
- **Path Parameters**:
  - `user_id`: User ID from JWT token (must match JWT user_id)
  - `task_id`: Task ID to delete
- **Success Response (204)**: No content
- **Error Responses**:
  - 401: Unauthorized access
  - 403: User ID mismatch or task doesn't belong to user
  - 404: Task not found

## Error Response Format
All error responses follow this format:
```json
{
  "detail": "Human-readable error message"
}
```

## Rate Limiting
- Unauthenticated requests: 100/hour per IP
- Authenticated requests: 1000/hour per user

## CORS Policy
- Allowed origins: Frontend domains only
- Allowed methods: GET, POST, PUT, PATCH, DELETE
- Allowed headers: Authorization, Content-Type, X-Requested-With
- Credentials: true (to support JWT cookies if used)

## Request Size Limits
- Maximum request body size: 1MB
- Maximum file uploads: Not supported (todo app doesn't need file uploads)

## Response Compression
- All responses are gzip compressed
- Minimum response size for compression: 1KB