---
id: 3
title: Create Backend AI MCP Spec
stage: spec
date: 2026-02-07
surface: agent
model: claude-sonnet-4-0-20240521
feature: backend-ai-mcp
branch: 003-backend-ai-mcp
user: noman
command: sp.specify
labels: [spec, backend, ai, mcp, chatbot]
links:
  spec: /home/noman/specs/003-backend-ai-mcp/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - /home/noman/specs/003-backend-ai-mcp/spec.md
  - /home/noman/specs/003-backend-ai-mcp/checklists/requirements.md
tests:
  - none
---

## Prompt

```text
Backend Phase III - AI Chatbot with MCP Server

Target Audience:
Backend developers expecting production-ready AI agent integration with MCP (Model Context Protocol) tools, stateless architecture, and database-driven conversation management.

Project Focus:
Build FastAPI chat endpoint integrated with OpenAI Agents SDK and MCP server that enables natural language task management while maintaining all Phase II REST endpoints.

Primary Goals:
- Chat endpoint: POST /api/{user_id}/chat (stateless, conversation in database)
- OpenAI Agents SDK integration for natural language understanding
- MCP server with 5 tools (add_task, list_tasks, complete_task, delete_task, update_task)
- Stateless architecture (all conversation state in database)
- Conversation and Message database models
- Phase II endpoints preserved and working

Success Criteria:

Functionality:
- POST /api/{user_id}/chat accepts conversation_id and message
- Creates new conversation if conversation_id not provided
- Loads conversation history from database
- Runs OpenAI agent with history + new message
- Agent selects appropriate MCP tool(s) based on user intent
- Saves user message and assistant response to database
- Returns response with conversation_id and tool_calls
- Server is stateless (no session memory, restarts don't lose conversations)
- All 5 MCP tools work correctly (add, list, complete, delete, update)
- MCP tools verify user ownership (user_id match)
- Phase II endpoints (/api/{user_id}/tasks/*) still work

Database Models:
- Conversation model (id, user_id, created_at, updated_at)
- Message model (id, conversation_id, user_id, role, content, tool_calls, created_at)
- Foreign keys enforced (conversations.user_id → users.id, messages.conversation_id → conversations.id)
- Indexes on conversation_id and user_id

MCP Tools (All Stateless):
- add_task(user_id, title, description?) → creates task, returns task_id
- list_tasks(user_id, status?) → returns array of tasks
- complete_task(user_id, task_id) → marks complete, returns task
- delete_task(user_id, task_id) → deletes task, returns confirmation
- update_task(user_id, task_id, title?, description?) → updates task, returns task

OpenAI Agent:
- Uses OpenAI Agents SDK (not custom prompting)
- System prompt guides natural language understanding
- Agent receives MCP tools as available functions
- Agent returns conversational responses with confirmations
- Agent never hallucinates task data (uses tools only)
- Agent handles errors gracefully

Security:
- JWT authentication on chat endpoint
- User_id from token matches URL user_id
- Conversation data isolated by user_id
- Message data isolated by user_id
- MCP tools verify user ownership before operations

Performance:
- Chat endpoint responds < 3 seconds
- MCP tool execution < 500ms each
- Database queries optimized (indexes used)
- Phase II endpoints maintain < 200ms response time

Constraints:

Technology Stack (Fixed):
- Backend: FastAPI, Python 3.10+
- AI: OpenAI Agents SDK
- MCP: Official MCP SDK
- ORM: SQLModel
- Database: Neon PostgreSQL (existing connection)
- Auth: JWT verification (existing)

API Scope:
- Phase II: All /api/{user_id}/tasks/* endpoints (preserved)
- Phase III: POST /api/{user_id}/chat (new)
- No streaming (batch responses acceptable)
- No WebSocket (HTTP only)

Database Scope:
- Phase II tables: User, Task (preserved)
- Phase III tables: Conversation, Message (new)
- Migrations handled (auto-create or Alembic)

MCP Server Scope:
- 5 tools only (add, list, complete, delete, update)
- Tools integrated within FastAPI (not separate process)
- Tools are stateless Python functions
- Tools use existing SQLModel Task model

Not Building:
- Streaming responses
- WebSocket real-time chat
- Multi-agent orchestration
- RAG or embeddings
- Custom AI model training
- Message editing/deletion
- Conversation folders
- Admin tools for viewing all conversations

Environment Variables (.env):
```
# Existing Phase II
NEON_DB_URL=postgresql://...
BETTER_AUTH_SECRET=...
FRONTEND_URL=http://localhost:3000

# New Phase III
OPENAI_API_KEY=sk-...
```

Project Structure:
```
backend/
├── main.py (FastAPI app, includes chat route)
├── models.py (add Conversation, Message models)
├── schemas.py (add chat request/response schemas)
├── routes/
│   ├── tasks.py (Phase II, preserved)
│   └── chat.py (Phase III, new)
├── mcp/
│   ├── server.py (MCP server initialization)
│   └── tools.py (5 MCP tools)
├── ai/
│   └── agent.py (OpenAI Agents SDK setup)
├── database.py (existing, no changes)
└── auth.py (existing, no changes)
```

Validation Checklist:

Database:
- Conversation table created
- Message table created
- Foreign keys enforced
- Indexes on user_id and conversation_id
- User isolation verified

MCP Tools:
- All 5 tools registered
- Tools are stateless
- Tools verify user ownership
- Tools interact with database via SQLModel
- Tools return structured JSON

OpenAI Agent:
- Agent uses OpenAI Agents SDK
- System prompt configured
- Loads conversation history from database
- Selects correct tools based on user intent
- Returns conversational responses
- Handles errors gracefully

Chat Endpoint:
- POST /api/{user_id}/chat works
- Accepts conversation_id and message
- Creates new conversation if needed
- Loads history from database
- Saves messages to database
- Returns response with tool_calls
- JWT authentication enforced
- User_id validation works

Phase II Preservation:
- All task CRUD endpoints still work
- No performance degradation
- Database schema compatible

Performance:
- Chat endpoint < 3 seconds
- MCP tools < 500ms each
- Phase II endpoints < 200ms

Security:
- JWT on chat endpoint
- Conversation isolation by user_id
- Message isolation by user_id
- MCP tools verify ownership

This specification ensures Phase III backend delivers AI-powered chat capabilities with proper MCP architecture while maintaining all Phase II functionality and security standards. for Hackathon-II Phase-III only
```

## Response snapshot

Created comprehensive specification for the Backend Phase III - AI Chatbot with MCP Server. The spec includes user scenarios, functional requirements, key entities, and success criteria. The feature will enable natural language task management through an AI agent with MCP tools while maintaining all Phase II functionality.

## Outcome

- ✅ Impact: Created complete specification for backend AI MCP feature
- 🧪 Tests: none
- 📁 Files: Created spec.md and requirements checklist
- 🔁 Next prompts: Proceed with planning phase
- 🧠 Reflection: Specification covers all required functionality while maintaining existing endpoints

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin planning phase