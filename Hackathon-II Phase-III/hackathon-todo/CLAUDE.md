# Todo Application - CLAUDE.md

This file serves as the root navigation guide for the Todo Full-Stack Web Application.

## Project Overview

This is a multi-user todo application built with:
- Next.js 16+ frontend with App Router
- FastAPI backend with SQLModel ORM
- Neon Serverless PostgreSQL database
- Better Auth for authentication with JWT tokens

## Repository Structure
```
hackathon-todo/
├── .spec-kit/
│   └── config.yaml                 # Spec-Kit configuration
├── specs/
│   ├── overview.md                 # High-level project overview
│   ├── architecture.md             # System architecture details
│   ├── features/
│   │   ├── authentication.md       # User signup/signin flows
│   │   ├── task-crud.md            # CRUD operations spec
│   │   └── task-completion.md      # Toggle completion spec
│   ├── api/
│   │   ├── rest-endpoints.md       # All API endpoint specs
│   │   └── jwt-security.md         # JWT implementation spec
│   ├── database/
│   │   ├── schema.md               # Database tables and relations
│   │   └── migrations.md           # Migration strategy
│   └── ui/
│       ├── components.md           # Reusable component specs
│       ├── pages.md                # Page layout specs
│       └── design-system.md        # Colors, typography, spacing
├── CLAUDE.md                       # Root navigation guide
├── README.md                       # Setup and run instructions
├── frontend/
│   ├── CLAUDE.md                   # Frontend-specific guide
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx                # Task list page
│   │   ├── signin/page.tsx
│   │   └── signup/page.tsx
│   ├── components/
│   │   ├── ui/                     # Button, Input, Modal, etc.
│   │   ├── auth/                   # LoginForm, SignupForm
│   │   └── tasks/                  # TaskList, TaskItem, TaskForm
│   ├── lib/
│   │   ├── api.ts                  # API client with JWT
│   │   ├── auth.ts                 # Better Auth config
│   │   └── utils.ts
│   ├── types/
│   │   └── index.ts                # TypeScript interfaces
│   ├── .env.local.example
│   ├── package.json
│   └── tsconfig.json
├── backend/
│   ├── CLAUDE.md                   # Backend-specific guide
│   ├── main.py                     # FastAPI app entry
│   ├── models.py                   # SQLModel definitions
│   ├── routes/
│   │   ├── auth.py                 # Auth endpoints
│   │   └── tasks.py                # Task CRUD endpoints
│   ├── middleware/
│   │   └── jwt_auth.py             # JWT verification
│   ├── database.py                 # DB connection
│   ├── schemas.py                  # Pydantic models
│   ├── .env.example
│   └── requirements.txt
└── docker-compose.yml              # Orchestrate both services
```

## Navigation

- For frontend development, refer to `frontend/CLAUDE.md`
- For backend development, refer to `backend/CLAUDE.md`
- For specifications, refer to the `specs/` directory
- For setup instructions, see `README.md`

## Development Workflow

1. Write feature specs in `specs/features/`
2. Implement features using Claude Code
3. Test functionality
4. Document changes

## Tech Stack

- Frontend: Next.js 16+, TypeScript, Tailwind CSS
- Backend: Python FastAPI, SQLModel, Pydantic
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth with JWT