# Todo API Backend

A secure, performant FastAPI backend that serves as the data layer for a Next.js frontend, implementing JWT-authenticated CRUD operations for tasks with Neon Serverless PostgreSQL storage and complete user isolation.

## Features

- JWT-based authentication with Better Auth integration
- Complete user data isolation
- RESTful API endpoints for task management
- Neon Serverless PostgreSQL database integration
- SQLModel ORM for database operations
- CORS configured for frontend integration

## Prerequisites

- Python 3.10+
- pip package manager
- Access to Neon Serverless PostgreSQL database

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file with the required environment variables:
   ```bash
   # Copy the example file
   cp .env.example .env
   ```

   Then update the values in `.env` with your actual configuration.

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `NEON_DB_URL` | Neon PostgreSQL connection string | `postgresql://...` |
| `BETTER_AUTH_SECRET` | Shared secret for JWT verification | `your_secret_here` |
| `BETTER_AUTH_URL` | Frontend URL for Better Auth | `http://localhost:3000` |
| `API_HOST` | Host to bind the server to | `0.0.0.0` |
| `API_PORT` | Port to run the server on | `8000` |
| `FRONTEND_URL` | Frontend origin for CORS | `http://localhost:3000` |
| `ENVIRONMENT` | Environment type | `development` |
| `LOG_LEVEL` | Logging level | `INFO` |

## Running the Application

### Development

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### Health Check

```
GET /health
```
Health check endpoint for monitoring system status.

### Authentication

```
GET /api/auth/me
```
Get current user info from JWT token. Requires Authorization header with Bearer token.

### Task Management

```
GET /api/{user_id}/tasks
```
Retrieve all tasks for the authenticated user with optional filtering and sorting.

**Query Parameters:**
- `status`: Filter by completion status ("all", "pending", "completed")
- `sort`: Sort order ("created", "title")

```
POST /api/{user_id}/tasks
```
Create a new task for the authenticated user.

**Request Body:**
```json
{
  "title": "Task title (required, 1-200 chars)",
  "description": "Task description (optional, max 1000 chars)"
}
```

```
GET /api/{user_id}/tasks/{task_id}
```
Retrieve details of a specific task owned by the authenticated user.

```
PUT /api/{user_id}/tasks/{task_id}
```
Update an existing task owned by the authenticated user.

```
DELETE /api/{user_id}/tasks/{task_id}
```
Delete a task owned by the authenticated user.

```
PATCH /api/{user_id}/tasks/{task_id}/complete
```
Toggle the completion status of a task owned by the authenticated user.

**Request Body:**
```json
{
  "completed": true  // Boolean value to set completion status
}
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Error Handling

All errors follow the ErrorResponse schema:
```json
{
  "detail": "Descriptive error message",
  "status_code": 401
}
```

## Database Schema

The application uses SQLModel to define the following entities:

### User
- `id`: String (Primary Key) - UUID from Better Auth
- `email`: String (Unique, Indexed) - User's email address
- `name`: String (Optional) - User's display name
- `created_at`: DateTime - Account creation timestamp

### Task
- `id`: Integer (Primary Key) - Auto-incrementing ID
- `user_id`: String (Foreign Key, Indexed) - References User.id
- `title`: String (Max 200 chars) - Task title
- `description`: String (Optional, Max 1000 chars) - Task description
- `completed`: Boolean (Indexed) - Completion status
- `created_at`: DateTime - Creation timestamp
- `updated_at`: DateTime - Last update timestamp

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

[Specify your license here]

## Support

For support, please contact [support information].