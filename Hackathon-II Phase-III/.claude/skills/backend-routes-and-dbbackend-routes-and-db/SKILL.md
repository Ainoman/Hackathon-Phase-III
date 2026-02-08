---
name: backend-routes-and-db
description: Generate backend routes, handle HTTP requests/responses, and connect to databases. Use for API and backend service development.
---

# Backend Routes & Database Integration

## Instructions

1. **Project setup**
   - Initialize backend framework (Express, Fastify, Django, etc.)
   - Configure environment variables
   - Set up folder structure (routes, controllers, services, models)

2. **Routing**
   - Define RESTful routes (GET, POST, PUT, DELETE)
   - Use route grouping and versioning
   - Validate request parameters and body

3. **Request & Response Handling**
   - Parse incoming requests
   - Implement proper status codes
   - Return consistent JSON responses
   - Handle errors with middleware

4. **Database Connection**
   - Connect to database (PostgreSQL, MySQL, MongoDB, etc.)
   - Define schemas/models
   - Perform CRUD operations
   - Use connection pooling

5. **Security & Reliability**
   - Input validation and sanitization
   - Authentication & authorization hooks
   - Centralized error handling
   - Logging and monitoring

## Best Practices
- Follow REST conventions
- Keep controllers thin, services reusable
- Never expose sensitive data
- Use async/await with proper error handling
- Write database-agnostic logic where possible
- Return predictable API responses

## Example Structure

```js
// routes/user.routes.js
import express from "express";
import { createUser, getUsers } from "../controllers/user.controller.js";

const router = express.Router();

router.post("/", createUser);
router.get("/", getUsers);

export default router;