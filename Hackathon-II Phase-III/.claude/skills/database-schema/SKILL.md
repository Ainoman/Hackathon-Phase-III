---
name: database-schema
description: Design relational database schemas with tables, migrations, and best practices. Use for backend and full-stack development.
---

# Database Schema Design

## Instructions

1. **Schema planning**
   - Identify core entities
   - Define relationships (one-to-one, one-to-many, many-to-many)
   - Normalize data to reduce redundancy

2. **Table creation**
   - Use clear, consistent naming conventions
   - Define primary keys and foreign keys
   - Choose appropriate data types
   - Add indexes for frequently queried columns

3. **Migrations**
   - Create versioned migration files
   - Ensure migrations are reversible (up/down)
   - Avoid destructive changes without backups
   - Apply migrations incrementally

4. **Constraints & integrity**
   - Use NOT NULL, UNIQUE, and CHECK constraints
   - Enforce referential integrity with foreign keys
   - Define cascading rules carefully

## Best Practices
- Prefer singular table names (e.g., `user`, not `users`)
- Always include timestamps (`created_at`, `updated_at`)
- Avoid premature optimization
- Keep migrations small and focused
- Document schema decisions

## Example Structure
```sql
-- users table
CREATE TABLE user (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- posts table
CREATE TABLE post (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES user(id) ON DELETE CASCADE,
  title VARCHAR(255) NOT NULL,
  content TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);