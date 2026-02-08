---
id: 1
title: Update Constitution
stage: constitution
date: 2026-02-06
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: 001-physical-ai-robotics
user: nomad
command: /sp.constitution
labels: [constitution, setup, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

```
/sp.constitution

Project: Todo Full-Stack Web Application - Hackathon II Spec-Driven Development

Core Principles:
- Spec-first development: Every feature begins with a specification before implementation
- Agentic workflow: Use Claude Code for ALL code generation - zero manual coding allowed
- User isolation: Each user's data must be completely separated and secure
- API-first architecture: Backend and frontend communicate exclusively through REST API
- Modern stack alignment: Follow Next.js 16+ App Router and FastAPI best practices

Key Standards:

Development Process:
- All implementations must reference corresponding spec files using @specs/path/to/spec.md
- Follow strict workflow: Write spec → Generate plan → Break into tasks → Implement via Claude Code
- Document all Claude Code prompts and iterations for judging review
- Maintain CLAUDE.md files at root, frontend, and backend levels for context guidance

Code Quality:
- TypeScript strict mode enabled for frontend
- Python type hints required for all backend functions
- No console.log or print statements in production code
- Error handling required for all API calls and database operations
- RESTful API conventions strictly followed

Authentication & Security:
- JWT tokens required for all API endpoints (except public routes)
- Shared BETTER_AUTH_SECRET between frontend and backend
- User ID validation: verify JWT user matches URL user_id parameter
- SQL injection prevention through SQLModel ORM usage only
- Password hashing managed by Better Auth (no custom implementation)

Database Standards:
- All models defined using SQLModel
- Foreign key constraints enforced (tasks.user_id → users.id)
- Timestamps (created_at, updated_at) on all mutable entities
- Database migrations tracked and version controlled
- Connection via Neon Serverless PostgreSQL only

API Design:
- Base path: /api/{user_id}/tasks
- Response format: JSON with consistent error structure
- HTTP status codes: 200 (success), 201 (created), 401 (unauthorized), 404 (not found), 500 (server error)
- Request validation using Pydantic models
- CORS configured for frontend origin only

Frontend Standards:
- Server components by default, client components only when interactivity required
- API calls centralized through /lib/api.ts client
- Tailwind CSS only for styling (no inline styles, no CSS modules)
- Form validation on both client and server side
- Loading states and error boundaries for all async operations

Monorepo Organization:
- Spec-Kit Plus structure with /.spec-kit/config.yaml
- Organized /specs folder: features/, api/, database/, ui/
- Frontend and backend in separate top-level directories
- Docker Compose for orchestrating both services
- Single README.md at root with setup instructions

Constraints:

Technical Limitations:
- Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS only
- Backend: Python 3.10+, FastAPI, SQLModel only
- Database: Neon Serverless PostgreSQL only
- Authentication: Better Auth with JWT plugin only
- No additional frameworks or libraries without spec justification

Functional Scope (Basic Level):
- 5 core CRUD operations: Create, Read, Update, Delete, Toggle Complete
- User authentication: Signup and Signin only (no password reset, no OAuth)
- Single task list view (no categories, tags, or advanced filtering)
- No real-time updates or WebSocket features
- No file attachments or rich text editing

Development Rules:
- Zero manual coding - all code generated via Claude Code
- All prompts and iterations documented for review
- No copy-pasting code from external sources
- Each feature must have corresponding spec before implementation
- Git commits must reference spec files in commit messages

Performance Requirements:
- API response time: < 200ms for CRUD operations
- Database queries: Use indexes on user_id and completed fields
- Frontend bundle size: < 500KB initial load
- Lighthouse score: 90+ for performance

Success Criteria:

Functionality:
- All 5 CRUD operations working correctly
- User can signup, signin, and logout
- JWT authentication enforced on all protected routes
- Each user sees only their own tasks (complete data isolation)
- Task completion toggling works without page refresh

Code Quality:
- Zero TypeScript errors in frontend build
- Zero Python type errors via mypy check
- All API endpoints return proper HTTP status codes
- Database schema matches specs/database/schema.md exactly
- No hardcoded credentials or secrets in codebase

Spec Alignment:
- Every implemented feature has corresponding spec file
- All specs follow Spec-Kit Plus conventions
- CLAUDE.md files provide accurate navigation guidance
- API implementation matches specs/api/rest-endpoints.md
- Database schema matches specs/database/schema.md

Security:
- JWT tokens expire after 7 days
- User ID from token matches URL user_id parameter
- SQL queries use parameterized statements (via SQLModel)
- Environment variables used for all secrets
- CORS restricted to frontend origin

Documentation:
- README.md includes setup instructions for both services
- All environment variables documented with examples
- API endpoints documented with request/response examples
- Spec files are complete and up-to-date
- All Claude Code prompts logged for judging review

Deployment Readiness:
- Docker Compose successfully runs both services
- Environment variables configurable via .env files
- Database migrations can be run independently
- Frontend builds without errors
- Backend passes health check endpoint

Judging Preparation:
- Process documentation: All spec → plan → task → implement steps recorded
- Prompt history: Claude Code prompts saved with context
- Iteration log: Changes and refinements documented
- Demo readiness: Application runs cleanly from docker-compose up
- Code walkthrough: Clear mapping between specs and implementation

Non-Negotiables:
- NO manual coding whatsoever
- ALL features must have specs written BEFORE implementation
- JWT authentication MUST be enforced on every protected endpoint
- User data isolation MUST be complete and verified
- Spec-Kit Plus folder structure MUST be followed exactly
```

## Response snapshot

Updated the constitution file with all the specified principles and constraints for the Todo Full-Stack Web Application project. The constitution now includes six core principles: Spec-first development, Agentic workflow, User isolation, API-first architecture, Modern stack alignment, and Security by default. It also covers technical constraints, development workflow, and governance requirements as specified in the user input.

## Outcome

- ✅ Impact: Updated constitution file with comprehensive project principles
- 🧪 Tests: No tests needed for this update
- 📁 Files: Updated .specify/memory/constitution.md with new principles
- 🔁 Next prompts: Ready for next development steps
- 🧠 Reflection: Constitution now properly defines project constraints

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution update
- Next experiment (smallest change to try): Begin feature specification