# Backend Development Guide: FastAPI Todo Backend

## Project Overview

This project implements a secure, performant FastAPI backend that serves as the data layer for a Next.js frontend. It implements JWT-authenticated CRUD operations for tasks with Neon Serverless PostgreSQL storage and complete user isolation.

## Tech Stack

- **Framework**: FastAPI
- **Database**: Neon Serverless PostgreSQL with SQLModel ORM
- **Authentication**: JWT tokens via Better Auth integration
- **Frontend Integration**: CORS configured for localhost:3000
- **Language**: Python 3.10+
- **Dependencies**: FastAPI 0.109.0, SQLModel 0.0.14, PyJWT 2.8.0, Uvicorn ASGI server, psycopg2-binary for PostgreSQL connectivity

## Architecture

### Project Structure
```
backend/
├── main.py                    # FastAPI app entry point, CORS, startup
├── models.py                  # SQLModel database models (User, Task)
├── schemas.py                 # Pydantic request/response models
├── database.py                # Database connection, engine, session
├── auth.py                    # JWT verification, get_current_user dependency
├── routes/
│   ├── __init__.py
│   ├── auth.py               # Auth endpoints (/api/auth/*)
│   └── tasks.py              # Task endpoints (/api/{user_id}/tasks/*)
├── middleware/
│   ├── __init__.py
│   └── cors.py               # CORS configuration
├── utils/
│   ├── __init__.py
│   └── logger.py             # Logging configuration
├── .env                       # Environment variables
├── requirements.txt           # Python dependencies
├── CLAUDE.md                  # Backend-specific instructions
└── README.md                  # Setup and run instructions
```

### Database Schema

#### User Entity
- `id`: String (Primary Key) - UUID from Better Auth
- `email`: String (Unique, Indexed) - User's email address
- `name`: String (Optional) - User's display name
- `created_at`: DateTime - Account creation timestamp

#### Task Entity
- `id`: Integer (Primary Key) - Auto-incrementing ID
- `user_id`: String (Foreign Key, Indexed) - References User.id
- `title`: String (Max 200 chars) - Task title
- `description`: String (Optional, Max 1000 chars) - Task description
- `completed`: Boolean (Indexed) - Completion status
- `created_at`: DateTime - Creation timestamp
- `updated_at`: DateTime - Last update timestamp

## Key Features

### Authentication
- JWT tokens validated using the shared BETTER_AUTH_SECRET
- User ID verification comparing token payload with URL parameter
- 401 Unauthorized responses for invalid/missing tokens
- 403 Forbidden responses for user ID mismatches

### Data Isolation
- All queries filtered by authenticated user_id
- User ownership validation on all operations
- 403 Forbidden responses when attempting to access other users' resources

### API Endpoints

#### Authentication Endpoints
- `GET /api/auth/me` - Get current user info from JWT token

#### Task CRUD Endpoints
- `GET /api/{user_id}/tasks` - List all tasks for authenticated user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{task_id}` - Get single task details
- `PUT /api/{user_id}/tasks/{task_id}` - Update task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion

#### Utility Endpoints
- `GET /health` - Health check (no auth required)

## Development Guidelines

### Setting Up the Environment
1. Create virtual environment: `python -m venv venv`
2. Activate virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Create `.env` file with required environment variables
5. Start the server: `uvicorn main:app --reload`

### Environment Variables
```
NEON_DB_URL=postgresql://...
BETTER_AUTH_SECRET=...
BETTER_AUTH_URL=http://localhost:3000
API_HOST=0.0.0.0
API_PORT=8000
FRONTEND_URL=http://localhost:3000
ENVIRONMENT=development
LOG_LEVEL=INFO
```

### Error Handling
- All database operations wrapped in try-catch blocks
- Proper HTTP status codes returned (200, 201, 400, 401, 403, 404, 500)
- Generic error messages to clients, detailed logs server-side
- Input validation with appropriate error responses

### Security Measures
- JWT token verification on all protected endpoints
- User ID comparison between token and URL parameter
- SQL injection prevention through SQLModel ORM usage
- Input validation and sanitization

## Running Tests

### Individual endpoints:
- Use Postman or curl to test endpoints
- Verify JWT authentication works properly
- Test error scenarios (invalid tokens, wrong user IDs, etc.)

### Integration:
- Run frontend and backend together
- Test complete user flows
- Verify data persistence in Neon database

### Database verification:
- Check Neon console for data operations

## Performance Targets

- API response times under 200ms for CRUD operations
- Database queries using indexes effectively
- Connection pooling configured for Neon
- Server startup time under 3 seconds

## Common Issues & Troubleshooting

### Database Connection Failed
- Verify your NEON_DB_URL is correct
- Check that Neon database is accessible
- Ensure SSL settings are properly configured

### JWT Authentication Errors
- Confirm BETTER_AUTH_SECRET matches frontend
- Verify JWT token format (should be "Bearer <token>")
- Check that token is not expired

### CORS Errors
- Verify FRONTEND_URL matches your actual frontend URL
- Check that your frontend is sending requests from the allowed origin

### Environment Variables Not Loading
- Ensure .env file is in the correct location
- Restart the server after changing environment variables

## API Usage Examples

### Creating a Task
```bash
curl -X POST http://localhost:8000/api/user123/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE" \
  -d '{"title": "Sample Task", "description": "Task description"}'
```

### Listing Tasks
```bash
curl -X GET http://localhost:8000/api/user123/tasks \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
```

### Updating a Task
```bash
curl -X PUT http://localhost:8000/api/user123/tasks/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE" \
  -d '{"title": "Updated Task Title"}'
```

## Dependencies

- Python 3.10+
- FastAPI 0.109.0
- SQLModel 0.0.14
- PyJWT 2.8.0
- Uvicorn ASGI server
- psycopg2-binary for PostgreSQL connectivity
- Neon Serverless PostgreSQL