<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles:
  - User isolation (expanded to include conversations/messages)
  - API-first architecture (expanded to include chat endpoint)
  - Security by default (expanded to include conversation/message isolation)
  - Technical Constraints (expanded to include Phase III features)
  - Development Workflow (expanded to include MCP tools and OpenAI Agents SDK)
  - Governance (expanded to include Phase III requirements)
Added sections: MCP Paradigm, Statelessness, Natural Language Processing
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md: Constitution Check section should reflect new principles - ⚠️ pending
  - .specify/templates/spec-template.md: Requirements section should align with new constraints - ⚠️ pending
  - .specify/templates/tasks-template.md: Task categorization should reflect new principles - ⚠️ pending
Follow-up TODOs: None
-->
# Todo App with AI Chatbot - Hackathon II Phase III Spec-Driven Development Constitution

## Core Principles

### Spec-first development
Every feature begins with a specification before implementation. Follow strict workflow: Write spec → Generate plan → Break into tasks → Implement via Claude Code. All implementations must reference corresponding spec files using @specs/path/to/spec.md. NO manual coding - ALL features need specs BEFORE implementation.

### Agentic workflow
Use Claude Code for ALL code generation - zero manual coding allowed. All prompts and iterations documented for review. No copy-pasting code from external sources. MCP paradigm: AI agents use MCP tools for ALL task operations.

### User isolation
Each user's data must be completely separated and secure. User ID validation: verify JWT user matches URL user_id parameter. User data isolation MUST be complete and verified. Tasks, conversations, and messages separated by user_id. Conversation/message data isolated by user_id. User A cannot access User B's chats.

### API-first architecture
Backend and frontend communicate exclusively through REST API. JWT tokens required for all API endpoints (except public routes). JWT authentication MUST be enforced on every protected endpoint including /api/{user_id}/chat. User ID from JWT must match URL user_id. POST /api/{user_id}/chat endpoint for AI processing with request: {conversation_id?: int, message: string} and response: {conversation_id: int, response: string, tool_calls: array}.

### Modern stack alignment
Follow Next.js 16+ App Router and FastAPI best practices. TypeScript strict mode enabled for frontend. Python type hints required for all backend functions. Follow FastAPI, Next.js, OpenAI SDK, and MCP SDK best practices. No console.log or print statements. Error handling on all async operations.

### Security by default
SQL injection prevention through SQLModel ORM usage only. Password hashing managed by Better Auth (no custom implementation). Shared BETTER_AUTH_SECRET between frontend and backend. Conversation/message data isolated by user_id. MCP tools verify user ownership. JWT on chat endpoint. Conversation isolation by user_id. Message isolation by user_id.

### MCP Paradigm
Stateless MCP server with 5 tools: add_task, list_tasks, complete_task, delete_task, update_task. Each tool receives user_id parameter. Tools interact with database via SQLModel. Tools return structured JSON. Integrated within FastAPI backend (not separate process). Tools are stateless. Tools verify user ownership.

### Statelessness
Stateless architecture: All conversation state in database, server holds nothing. Conversation history loads from database (not memory). Chat endpoint is stateless: Server forgets everything after response. MCP tools MUST be stateless. Conversation history MUST load from database.

### Natural Language Processing
AI Agent uses OpenAI Agents SDK for natural language understanding. Loads conversation history from database (not memory). Selects appropriate MCP tools based on user intent. Returns conversational responses with confirmations. Never hallucinates task data (uses tools only). Natural language patterns: "add/create X" → add_task, "show/list tasks" → list_tasks, "complete/done task X" → complete_task, "delete/remove task X" → delete_task, "update/change task X" → update_task.

## Technical Constraints

Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS, OpenAI ChatKit only. Backend: Python 3.10+, FastAPI, SQLModel, OpenAI Agents SDK, Official MCP SDK only. Database: Neon Serverless PostgreSQL only. Authentication: Better Auth with JWT plugin only. No additional frameworks or libraries without spec justification.

Functional Scope (Basic Level): 5 core CRUD operations: Create, Read, Update, Delete, Toggle Complete. User authentication: Signup and Signin only (no password reset, no OAuth). Single task list view (no categories, tags, or advanced filtering). No real-time updates or WebSocket features. No file attachments or rich text editing.

Phase II preserved: All CRUD endpoints (/api/{user_id}/tasks/*), Traditional UI (forms, buttons), User signup/signin, JWT authentication, Response times < 200ms.

Phase III features: ChatKit UI for conversational interface, Chat endpoint with AI processing, MCP server with 5 tools, Conversation and Message database models, Natural language task management, Chat response time < 3 seconds.

NOT Required: Streaming responses, Voice input/output, Multi-language support, RAG or embeddings, Custom AI training, Multi-agent orchestration, Advanced NLP beyond intent detection.

Database: SQLModel for all models, Foreign keys enforced, Neon Serverless PostgreSQL, Phase II tables: User, Task (preserved), Phase III tables: Conversation, Message (new), Indexes on: user_id, conversation_id, completed.

## Development Workflow

All implementations must reference corresponding spec files using @specs/path/to/spec.md. Follow strict workflow: Write spec → Generate plan → Break into tasks → Implement via Claude Code. Document all Claude Code prompts and iterations for judging review. Zero manual coding - all code generated via Claude Code. Each feature must have corresponding spec before implementation. Git commits must reference spec files in commit messages.

MCP tools follow Official SDK patterns. OpenAI Agents SDK integrated correctly. MCP tools MUST be stateless. Conversation history MUST load from database. Phase II functionality MUST NOT break. OpenAI Agents SDK for AI logic (not custom prompting). Official MCP SDK for MCP server.

## Governance

All implementations must follow the spec-first approach. Every feature begins with a specification before implementation. Zero manual coding whatsoever. All features must have specs written BEFORE implementation. JWT authentication MUST be enforced on every protected endpoint. User data isolation MUST be complete and verified. Spec-Kit Plus folder structure MUST be followed exactly.

JWT authentication on chat endpoint. Complete user data isolation (tasks + conversations + messages). MCP tools MUST be stateless. Conversation history MUST load from database. Phase II functionality MUST NOT break. OpenAI Agents SDK for AI logic (not custom prompting). Official MCP SDK for MCP server.

Phase II Still Works: All CRUD operations functional, Traditional UI works, JWT authentication enforced, User data isolation maintained.

Phase III Works: User can chat with AI to manage tasks, AI interprets natural language correctly (90%+ accuracy), Conversation history persists in database, Can resume conversation after server restart, All 5 MCP tools execute successfully, Friendly confirmations for all actions, Errors handled gracefully, ChatKit UI renders correctly.

Code Quality: Zero TypeScript/Python errors, All specs have corresponding implementations, Phase II tests still pass, MCP tools follow Official SDK patterns, OpenAI Agents SDK integrated correctly.

Security: JWT on chat endpoint, Conversation isolation by user_id, Message isolation by user_id, User A cannot access User B's chats.

Performance: Phase II endpoints: < 200ms (maintained), Chat endpoint: < 3 seconds, MCP tool calls: < 500ms each.

Validation Checklist:
MCP: 5 tools registered and working, Tools are stateless, Tools verify user ownership, Tools return structured JSON.
Agent: Agent uses OpenAI Agents SDK, Loads conversation from database, Selects correct tools, Provides conversational responses.
Chat: POST /api/{user_id}/chat works, Creates/loads conversations, Saves messages to database, Returns response with tool_calls, Stateless (survives restart).
Database: Conversation and Message tables exist, User isolation enforced, History loads correctly.
Frontend: ChatKit configured and working, Messages display correctly, Can create new conversation.
Integration: Tasks created via chat appear in Phase II UI, Tasks created via Phase II UI visible in chat, Both interfaces use same data.
Phase II Regression: All Phase II features still work, No performance degradation.

**Version**: 1.1.0 | **Ratified**: 2026-02-06 | **Last Amended**: 2026-02-07