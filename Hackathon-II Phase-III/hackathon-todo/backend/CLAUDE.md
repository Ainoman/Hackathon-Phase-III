# Todo Application - Backend CLAUDE.md

This file serves as the backend-specific guide for the Todo Full-Stack Web Application.

## Backend Overview

The backend is built with:
- FastAPI for the web framework
- SQLModel for ORM and database operations
- Pydantic for request/response validation
- Python for business logic
- JWT for authentication

## Directory Structure
```
backend/
├── main.py                   # FastAPI app entry point
├── models.py                 # SQLModel database models
├── schemas.py                # Pydantic request/response models
├── database.py               # Database connection and session management
├── routes/
│   ├── auth.py              # Authentication endpoints (Better Auth)
│   └── tasks.py             # Task CRUD endpoints
├── middleware/
│   └── jwt_auth.py          # JWT verification middleware
├── .env.example             # Example environment variables
├── requirements.txt         # Python dependencies
└── alembic/
    ├── env.py              # Alembic environment
    ├── script.py.mako      # Migration template
    └── versions/           # Migration files
```

## Technology Stack

### Core Technologies
- **Framework**: FastAPI
- **Language**: Python 3.9+
- **ORM**: SQLModel (SQLAlchemy + Pydantic)
- **Validation**: Pydantic v2
- **Database**: PostgreSQL (via Neon Serverless)

### Authentication
- **Library**: Better Auth (handles user management)
- **Token Format**: JWT (JSON Web Tokens)
- **Verification**: RS256 algorithm
- **Storage**: httpOnly cookies

### API Documentation
- **Auto-generation**: Swagger UI and ReDoc
- **Specification**: OpenAPI 3.0
- **Interactive Testing**: Built-in API playground

## Development Workflow

### 1. Model Development
1. Define data models in `models.py` using SQLModel
2. Follow database schema spec in `specs/database/schema.md`
3. Implement relationships between models
4. Add proper validation and constraints
5. Test with sample data

### 2. Endpoint Development
1. Review API contracts in `specs/api/rest-endpoints.md`
2. Create Pydantic schemas in `schemas.py`
3. Implement endpoint logic in `routes/tasks.py`
4. Add authentication and authorization checks
5. Test with FastAPI's interactive docs

### 3. Middleware Implementation
1. Follow JWT security spec in `specs/api/jwt-security.md`
2. Implement JWT verification in `middleware/jwt_auth.py`
3. Add user ID validation logic
4. Test token validation and error handling
5. Document security measures

## Key Files and Their Purpose

### 1. Application Entry Point (`main.py`)
- FastAPI app initialization
- CORS configuration
- Route registration
- Event handlers (startup/shutdown)

### 2. Database Models (`models.py`)
- SQLModel definitions
- Table relationships
- Validation rules
- Custom methods

### 3. Request/Response Schemas (`schemas.py`)
- Pydantic models for validation
- Input/output representations
- Request body definitions
- Response format definitions

### 4. Database Connection (`database.py`)
- Database engine setup
- Session management
- Connection pooling
- Async support

### 5. Authentication Middleware (`middleware/jwt_auth.py`)
- JWT token verification
- User identity extraction
- Authorization checks
- Error handling

## API Design Principles

### 1. RESTful Design
- Resource-based URLs
- Standard HTTP methods
- Proper status codes
- Consistent response formats

### 2. Security First
- Authentication on protected endpoints
- Authorization checks
- Input validation
- SQL injection prevention

### 3. Type Safety
- Pydantic models for validation
- Type hints throughout
- Automatic documentation
- Runtime validation

## Authentication Flow

### 1. Token Verification
1. Extract JWT from Authorization header
2. Verify token signature using public key
3. Check token expiration
4. Extract user ID from claims
5. Validate user ID against URL parameter

### 2. User Isolation
- Verify JWT user_id matches URL user_id
- Query database with user_id constraint
- Return 403 for mismatched IDs
- Log security events

## Error Handling

### 1. HTTP Status Codes
- 200: Success (GET, PUT, PATCH)
- 201: Created (POST)
- 204: No Content (DELETE)
- 400: Bad Request (validation errors)
- 401: Unauthorized (invalid/missing JWT)
- 403: Forbidden (user ID mismatch)
- 404: Not Found (resource doesn't exist)
- 500: Internal Server Error

### 2. Error Response Format
```json
{
  "detail": "Human-readable error message"
}
```

## Database Operations

### 1. SQLModel Best Practices
- Use TypedDict for result types when needed
- Implement proper relationships
- Use async session for concurrent operations
- Apply proper indexing strategies

### 2. Transaction Management
- Use context managers for sessions
- Handle rollbacks appropriately
- Implement connection pooling
- Monitor performance

## Environment Variables

### Required Variables
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_PUBLIC_KEY`: Public key for JWT verification
- `JWT_PRIVATE_KEY`: Private key for JWT signing (if needed)
- `JWT_ALGORITHM`: Algorithm used for signing (RS256)
- `ALLOWED_ORIGINS`: Comma-separated list of allowed origins

### Example `.env`
```
DATABASE_URL=postgresql://user:password@localhost/dbname
JWT_PUBLIC_KEY=-----BEGIN PUBLIC KEY-----\n...
JWT_PRIVATE_KEY=-----BEGIN PRIVATE KEY-----\n...
JWT_ALGORITHM=RS256
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3001
```

## Common Patterns

### 1. Dependency Injection
```python
async def get_db_session():
    async with AsyncSession(engine) as session:
        yield session
```

### 2. Authentication Dependency
```python
async def verify_token(token: str = Security(oauth2_scheme)) -> dict:
    try:
        payload = jwt.decode(token, public_key, algorithms=[JWT_ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### 3. CRUD Operations
```python
async def get_user_tasks(db: AsyncSession, user_id: UUID, completed: Optional[bool] = None):
    query = select(Task).where(Task.user_id == user_id)
    if completed is not None:
        query = query.where(Task.completed == completed)
    result = await db.execute(query)
    return result.scalars().all()
```

## Performance Optimization

### 1. Database Queries
- Use proper indexing
- Implement pagination for large datasets
- Use selectin/joined loading for relationships
- Monitor query performance

### 2. Async Operations
- Use async/await throughout
- Implement connection pooling
- Handle concurrent requests efficiently
- Monitor resource usage

## Testing Strategy

### 1. Unit Tests
- Model validation tests
- Schema validation tests
- Utility function tests
- Mock external dependencies

### 2. Integration Tests
- API endpoint tests
- Database operation tests
- Authentication flow tests
- Error condition tests

## API Documentation

### 1. Auto-Generated Docs
- Available at `/docs` (Swagger UI)
- Available at `/redoc` (ReDoc)
- Interactive API testing
- Request/response examples

### 2. Schema Validation
- Automatic request validation
- Response serialization
- Type checking
- Error message generation

## Monitoring and Logging

### 1. Application Logs
- Request/response logging
- Error tracking
- Performance metrics
- Security events

### 2. Health Checks
- Database connectivity
- API availability
- Performance metrics
- Resource usage

This guide should help with backend development following the established patterns and architecture.