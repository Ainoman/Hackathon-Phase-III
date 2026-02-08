# Todo Application - Database Schema Spec

## Purpose
Define the database schema for the todo application using Neon Serverless PostgreSQL with SQLModel ORM.

## Database Information
- **Database Type**: Neon Serverless PostgreSQL
- **ORM**: SQLModel (SQLAlchemy + Pydantic)
- **Migration Tool**: Alembic

## Database Tables

### 1. users Table (Managed by Better Auth)
Better Auth automatically creates and manages the users table with the following structure:
```sql
CREATE TABLE auth_user (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    email_verified BOOLEAN DEFAULT FALSE,
    name VARCHAR(255),
    image TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

**Indexes**:
- `idx_auth_user_email`: ON email (UNIQUE)
- `idx_auth_user_created_at`: ON created_at

### 2. tasks Table (Application Specific)
Application-managed table for storing user tasks:
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES auth_user(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

**Indexes**:
- `idx_tasks_user_id`: ON user_id (for user-based queries)
- `idx_tasks_completed`: ON completed (for filtering completed tasks)
- `idx_tasks_user_completed`: ON (user_id, completed) (composite index for efficient filtering)
- `idx_tasks_created_at`: ON created_at (for ordering by creation date)

## SQLModel Definitions

### User Model (Extended from Better Auth)
```python
# This model represents the structure from Better Auth
class User(SQLModel, table=True):
    __tablename__ = "auth_user"  # Using Better Auth's table

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(sa_column=Column("email", String, unique=True))
    email_verified: bool = Field(default=False)
    name: Optional[str] = None
    image: Optional[str] = None
    created_at: datetime = Field(default=datetime.utcnow())
    updated_at: datetime = Field(default=datetime.utcnow())
```

### Task Model
```python
class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: int = Field(default=None, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="auth_user.id")
    title: str = Field(sa_column=Column(String, nullable=False))
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default=datetime.utcnow())
    updated_at: datetime = Field(default=datetime.utcnow())

    # Relationship to user
    user: Optional[User] = Relationship(back_populates="tasks")
```

## Relationships
- **One-to-Many**: User → Tasks (one user can have many tasks)
- **Foreign Key Constraint**: tasks.user_id → auth_user.id
- **Cascade Delete**: When a user is deleted, all their tasks are automatically deleted

## Constraints and Validation

### 1. Primary Keys
- `users.id`: UUID primary key with auto-generation
- `tasks.id`: Auto-incrementing integer primary key

### 2. Foreign Keys
- `tasks.user_id` references `auth_user.id`
- ON DELETE CASCADE: When user is deleted, tasks are deleted

### 3. Unique Constraints
- `users.email`: Must be unique across all users

### 4. Not Null Constraints
- `users.email`: Required field
- `tasks.title`: Required field
- `tasks.user_id`: Required field

### 5. Default Values
- `users.email_verified`: FALSE by default
- `users.created_at`: Current timestamp
- `users.updated_at`: Current timestamp
- `tasks.completed`: FALSE by default
- `tasks.created_at`: Current timestamp
- `tasks.updated_at`: Current timestamp

## Indexing Strategy

### 1. Essential Indexes
- `idx_tasks_user_id`: Critical for user-specific queries
- `idx_tasks_completed`: Important for filtering completed tasks
- `idx_tasks_user_completed`: Composite index for common user + completion queries

### 2. Performance Indexes
- `idx_tasks_created_at`: For ordering and time-based queries
- Potential composite indexes for complex queries

### 3. Index Maintenance
- Regular monitoring of index usage
- Removal of unused indexes to improve write performance
- Addition of new indexes based on query patterns

## Data Types

### 1. User Table
- `id`: UUID (Universally Unique Identifier)
- `email`: VARCHAR(255) - Variable length string
- `email_verified`: BOOLEAN - True/False value
- `name`: VARCHAR(255) - Optional user name
- `image`: TEXT - URL to user profile image
- `created_at`, `updated_at`: TIMESTAMP WITH TIME ZONE

### 2. Task Table
- `id`: SERIAL - Auto-incrementing integer
- `user_id`: UUID - Foreign key to users table
- `title`: VARCHAR(255) - Task title (required)
- `description`: TEXT - Optional task description
- `completed`: BOOLEAN - Completion status
- `created_at`, `updated_at`: TIMESTAMP WITH TIME ZONE

## Migration Strategy

### 1. Initial Migration
- Create tasks table with all required fields and constraints
- Create all essential indexes
- Set up foreign key relationships
- Configure cascade delete behavior

### 2. Future Migrations
- Use Alembic for schema evolution
- Implement backward-compatible changes
- Plan for zero-downtime deployments
- Maintain data integrity during migrations

## Performance Considerations

### 1. Query Optimization
- Use indexed fields in WHERE clauses
- Leverage composite indexes for multi-field queries
- Limit result sets with pagination
- Use appropriate JOIN strategies

### 2. Connection Management
- Implement connection pooling
- Optimize query timeouts
- Handle connection failures gracefully
- Monitor connection usage

### 3. Scalability
- Plan for horizontal scaling if needed
- Optimize for common query patterns
- Consider read replicas for heavy read loads
- Implement caching strategies

## Security Considerations

### 1. Access Control
- All database access through application layer
- Parameterized queries to prevent SQL injection
- Role-based access control at database level
- Encryption of sensitive data at rest

### 2. Data Protection
- Proper backup strategies
- Point-in-time recovery capabilities
- Audit logging for sensitive operations
- Compliance with data protection regulations

## Backup and Recovery

### 1. Backup Strategy
- Automated daily backups
- Point-in-time recovery capability
- Off-site backup storage
- Regular backup verification

### 2. Recovery Procedures
- Documented recovery procedures
- Regular disaster recovery testing
- Automated failover capabilities
- Data integrity verification

## Monitoring

### 1. Database Metrics
- Query performance monitoring
- Connection pool utilization
- Disk space usage
- Replication lag (if applicable)

### 2. Alerting
- Threshold-based alerts for performance issues
- Space exhaustion warnings
- Connection pool exhaustion alerts
- Query timeout notifications