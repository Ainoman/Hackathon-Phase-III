# Todo Application - Architecture

## System Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                        Browser (Client)                      │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         Next.js 16+ Frontend (Port 3000)            │   │
│  │  - App Router (Server & Client Components)          │   │
│  │  - Better Auth (JWT Token Management)               │   │
│  │  - Tailwind CSS UI                                   │   │
│  │  - TypeScript                                        │   │
│  └─────────────────────────────────────────────────────┘   │
│                          │                                   │
│                    HTTP + JWT Token                          │
│                          ▼                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│              FastAPI Backend (Port 8000)                     │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  - REST API Endpoints (/api/{user_id}/tasks)        │   │
│  │  - JWT Verification Middleware                       │   │
│  │  - SQLModel ORM                                      │   │
│  │  - Pydantic Request/Response Models                  │   │
│  └─────────────────────────────────────────────────────┘   │
│                          │                                   │
│                    SQL Queries                               │
│                          ▼                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│           Neon Serverless PostgreSQL                         │
│  Tables: users (Better Auth), tasks (user_id FK)            │
│  Indexes: user_id, completed                                 │
└─────────────────────────────────────────────────────────────┘
```

## Authentication Flow
```
1. User visits /signup or /signin
2. Better Auth creates session + JWT token
3. Frontend stores JWT (httpOnly cookie or secure storage)
4. Every API request includes: Authorization: Bearer <JWT>
5. Backend middleware verifies JWT signature
6. Backend extracts user_id from JWT
7. Backend validates URL user_id matches JWT user_id
8. Backend filters all queries by authenticated user_id
```

## Data Flow (Create Task Example)
```
User Input → Frontend Form → Validation → POST /api/{user_id}/tasks
                                              ↓
                                    Backend JWT Verification
                                              ↓
                                    User ID Match Check
                                              ↓
                                    SQLModel Create Task
                                              ↓
                                    Database Insert
                                              ↓
                                    Return Task JSON
                                              ↓
Frontend Update UI → Show Success Message
```

## Components

### Frontend Components
- **Layout**: Main layout with navigation
- **Authentication**: Signup and signin pages
- **Task Components**: Task list, task item, task form
- **UI Components**: Reusable buttons, inputs, modals

### Backend Components
- **Models**: SQLModel database models
- **Routes**: API endpoints for tasks and auth
- **Middleware**: JWT verification
- **Schemas**: Pydantic request/response models

### Database Schema
- **users**: Created by Better Auth (id, email, name, etc.)
- **tasks**: (id, user_id, title, description, completed, created_at, updated_at)

## Security Considerations
- JWT token verification on all protected endpoints
- User ID validation to prevent cross-user data access
- Parameterized queries to prevent SQL injection
- XSS protection through React's built-in escaping