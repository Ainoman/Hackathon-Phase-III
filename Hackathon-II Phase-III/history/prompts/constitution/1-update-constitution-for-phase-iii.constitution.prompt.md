---
id: 1
title: Update Constitution for Phase III
stage: constitution
date: 2026-02-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 001-fastapi-todo-backend
user: noman
command: sp.constitution
labels: [constitution, phase-iii, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

```text
Project: Todo App with AI Chatbot - Hackathon II Phase III

Core Principles:
- Spec-first development with Claude Code (zero manual coding)
- Stateless architecture: All conversation state in database, server holds nothing
- User isolation: Tasks, conversations, and messages separated by user_id
- MCP paradigm: AI agents use MCP tools for ALL task operations
- Phase II functionality preserved: Traditional UI and REST API still work

Key Standards:

Code Quality:
- TypeScript strict mode (frontend)
- Python type hints (backend)
- No console.log or print statements
- Error handling on all async operations
- Follow FastAPI, Next.js, OpenAI SDK, and MCP SDK best practices

Authentication & Security:
- JWT tokens required on all protected endpoints (including /api/{user_id}/chat)
- User ID from JWT must match URL user_id
- SQLModel ORM only (prevents SQL injection)
- Conversation/message data isolated by user_id
- MCP tools verify user ownership

Database:
- SQLModel for all models
- Foreign keys enforced
- Neon Serverless PostgreSQL
- Phase II tables: User, Task (preserved)
- Phase III tables: Conversation, Message (new)
- Indexes on: user_id, conversation_id, completed

Technology Stack:
- Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS, OpenAI ChatKit
- Backend: FastAPI, SQLModel, OpenAI Agents SDK, Official MCP SDK
- Database: Neon PostgreSQL
- Auth: Better Auth with JWT

MCP Server:
- 5 stateless tools: add_task, list_tasks, complete_task, delete_task, update_task
- Each tool receives user_id parameter
- Tools interact with database via SQLModel
- Tools return structured JSON
- Integrated within FastAPI backend (not separate process)

AI Agent (OpenAI Agents SDK):
- System prompt for natural language understanding
- Loads conversation history from database (not memory)
- Selects appropriate MCP tools based on user intent
- Returns conversational responses with confirmations
- Never hallucinates task data (uses tools only)

Chat Endpoint:
- POST /api/{user_id}/chat
- Request: {conversation_id?: int, message: string}
- Response: {conversation_id: int, response: string, tool_calls: array}
- Flow: Load history → Save user message → Run agent → Save assistant message → Return
- Stateless: Server forgets everything after response

Natural Language Patterns:
- "add/create X" → add_task
- "show/list tasks" → list_tasks
- "complete/done task X" → complete_task
- "delete/remove task X" → delete_task
- "update/change task X" → update_task

Constraints:

What's Preserved (Phase II):
- All CRUD endpoints (/api/{user_id}/tasks/*)
- Traditional UI (forms, buttons)
- User signup/signin
- JWT authentication
- Response times < 200ms

What's New (Phase III):
- ChatKit UI for conversational interface
- Chat endpoint with AI processing
- MCP server with 5 tools
- Conversation and Message database models
- Natural language task management
- Chat response time < 3 seconds

NOT Required:
- Streaming responses
- Voice input/output
- Multi-language support
- RAG or embeddings
- Custom AI training
- Multi-agent orchestration
- Advanced NLP beyond intent detection

Environment Variables (.env):
```
# Phase II (existing)
NEON_DB_URL=postgresql://neondb_owner:npg_srmJF4l6QEbU@ep-small-brook-a72bcygi-pooler.ap-southeast-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require
BETTER_AUTH_SECRET=RRtFKmRM80zGE4gbdelm7H93tzC0S672
BETTER_AUTH_URL=http://localhost:3000
FRONTEND_URL=http://localhost:3000

# Phase III (new)
OPENAI_API_KEY=sk-...
```

Success Criteria:

Phase II Still Works:
- All CRUD operations functional
- Traditional UI works
- JWT authentication enforced
- User data isolation maintained

Phase III Works:
- User can chat with AI to manage tasks
- AI interprets natural language correctly (90%+ accuracy)
- Conversation history persists in database
- Can resume conversation after server restart
- All 5 MCP tools execute successfully
- Friendly confirmations for all actions
- Errors handled gracefully
- ChatKit UI renders correctly

Code Quality:
- Zero TypeScript/Python errors
- All specs have corresponding implementations
- Phase II tests still pass
- MCP tools follow Official SDK patterns
- OpenAI Agents SDK integrated correctly

Security:
- JWT on chat endpoint
- Conversation isolation by user_id
- Message isolation by user_id
- User A cannot access User B's chats

Performance:
- Phase II endpoints: < 200ms (maintained)
- Chat endpoint: < 3 seconds
- MCP tool calls: < 500ms each

Non-Negotiables:
- NO manual coding
- ALL features need specs BEFORE implementation
- JWT authentication on chat endpoint
- Complete user data isolation (tasks + conversations + messages)
- MCP tools MUST be stateless
- Conversation history MUST load from database
- Phase II functionality MUST NOT break
- OpenAI Agents SDK for AI logic (not custom prompting)
- Official MCP SDK for MCP server

Validation Checklist:

MCP:
□ 5 tools registered and working
□ Tools are stateless
□ Tools verify user ownership
□ Tools return structured JSON

Agent:
□ Agent uses OpenAI Agents SDK
□ Loads conversation from database
□ Selects correct tools
□ Provides conversational responses

Chat:
□ POST /api/{user_id}/chat works
□ Creates/loads conversations
□ Saves messages to database
□ Returns response with tool_calls
□ Stateless (survives restart)

Database:
□ Conversation and Message tables exist
□ User isolation enforced
□ History loads correctly

Frontend:
□ ChatKit configured and working
□ Messages display correctly
□ Can create new conversation

Integration:
□ Tasks created via chat appear in Phase II UI
□ Tasks created via Phase II UI visible in chat
□ Both interfaces use same data

Phase II Regression:
□ All Phase II features still work
□ No performance degradation
```
```

## Response snapshot

Updated the constitution file to include all Phase III requirements while preserving the existing principles. The new constitution now includes sections for MCP paradigm, statelessness, and natural language processing, along with expanded principles covering the AI chatbot functionality.

## Outcome

- ✅ Impact: Updated constitution to include Phase III requirements for AI chatbot and MCP tools
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with version 1.1.0
- 🔁 Next prompts: Continue with Phase III implementation following the updated constitution
- 🧠 Reflection: The constitution now properly covers both Phase II and Phase III requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin Phase III feature implementation following the updated constitution