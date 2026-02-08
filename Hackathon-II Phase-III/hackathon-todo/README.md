# Todo Full-Stack Web Application

A multi-user todo application built with Next.js, FastAPI, and Neon PostgreSQL.

## Overview

This is a full-stack todo application that allows users to create accounts, manage their tasks, and track their productivity. The application features modern authentication with Better Auth, responsive UI with Next.js, and a robust backend API with FastAPI.

## Features

- User authentication (signup/signin)
- Create, read, update, and delete tasks
- Mark tasks as complete/incomplete
- User isolation (each user sees only their tasks)
- Responsive design for desktop and mobile
- JWT-based authentication
- RESTful API endpoints

## Tech Stack

- **Frontend**: Next.js 16+, TypeScript, Tailwind CSS
- **Backend**: Python FastAPI, SQLModel, Pydantic
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Deployment**: Docker Compose

## Architecture

The application follows a monorepo structure with clear separation between frontend and backend:

```
hackathon-todo/
├── frontend/           # Next.js application
├── backend/            # FastAPI application
├── specs/              # Feature specifications
├── .env.example        # Environment variables
└── docker-compose.yml  # Service orchestration
```

### System Architecture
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

## Prerequisites

- Docker and Docker Compose
- Node.js (for local development without Docker)
- Python 3.9+ (for local backend development)

## Setup

### Option 1: Docker Compose (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd hackathon-todo
```

2. Copy environment files:
```bash
cp .env.example .env
cp frontend/.env.local.example frontend/.env.local
cp backend/.env.example backend/.env
```

3. Update environment variables as needed in the copied files

4. Start the services:
```bash
docker-compose up --build
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Backend API Docs: http://localhost:8000/docs

### Option 2: Local Development

#### Backend Setup
1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set environment variables:
```bash
cp .env.example .env
# Update values in .env as needed
```

5. Start the backend:
```bash
uvicorn main:app --reload --port 8000
```

#### Frontend Setup
1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set environment variables:
```bash
cp .env.local.example .env.local
# Update values in .env.local as needed
```

4. Start the frontend:
```bash
npm run dev
```

## API Endpoints

### Authentication (handled by Better Auth)
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login existing user
- `POST /api/auth/logout` - Logout user

### Task Management
- `POST /api/{user_id}/tasks` - Create task
- `GET /api/{user_id}/tasks` - Get all tasks for user
- `GET /api/{user_id}/tasks/{id}` - Get single task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion status

All task endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <JWT_TOKEN>
```

## Environment Variables

### Frontend
- `NEXT_PUBLIC_API_BASE_URL` - Backend API base URL
- `NEXT_PUBLIC_BETTER_AUTH_URL` - Better Auth URL

### Backend
- `DATABASE_URL` - PostgreSQL connection string
- `JWT_PUBLIC_KEY` - Public key for JWT verification
- `JWT_PRIVATE_KEY` - Private key for JWT signing
- `JWT_ALGORITHM` - Algorithm used for signing (RS256)
- `ALLOWED_ORIGINS` - Comma-separated list of allowed origins

## Development

### Running Tests
Backend tests:
```bash
cd backend
pytest
```

Frontend tests:
```bash
cd frontend
npm test
```

### Database Migrations
The application uses Alembic for database migrations:
```bash
cd backend
alembic revision --autogenerate -m "description"
alembic upgrade head
```

### Code Formatting
- Frontend: ESLint and Prettier
- Backend: Black and isort

## Security

- JWT tokens with RS256 algorithm for authentication
- httpOnly cookies for secure token storage
- User isolation - users can only access their own data
- Input validation using Pydantic models
- SQL injection prevention via SQLModel parameterized queries
- CSRF protection

## Deployment

The application is designed to be deployed with Docker. For production deployment:

1. Update environment variables for production
2. Set up a production-grade PostgreSQL database (like Neon Serverless)
3. Configure SSL certificates
4. Set up a reverse proxy (nginx, Traefik)
5. Implement proper logging and monitoring

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make changes following the established patterns
4. Add tests if applicable
5. Update documentation as needed
6. Commit changes with descriptive messages
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Next.js for the frontend framework
- FastAPI for the backend framework
- SQLModel for the ORM
- Better Auth for authentication
- Neon for the PostgreSQL hosting