# Todo Application - Database Migration Strategy

## Purpose
Define the database migration strategy for the todo application using Alembic with Neon Serverless PostgreSQL.

## Migration Tool
- **Primary Tool**: Alembic (recommended for SQLAlchemy/SQLModel)
- **Alternative**: Manual SQL scripts (for simple changes)
- **Version Control**: Git for migration files

## Migration Configuration

### 1. Alembic Setup
- Initialize Alembic in the backend directory
- Configure for SQLModel compatibility
- Set up environment for both development and production
- Define migration file naming convention

### 2. Environment Configuration
```ini
[alembic]
script_location = alembic
file_template = %%(year)d%%(month).2d%%(day).2d_%%(rev)s_%%(slug)s
prepend_sys_path = .

[post_write_hooks]
hooks = black, isort
black.type = exec
black.executable = black
isort.type = exec
isort.executable = isort
```

### 3. Database Connection
- Use environment variables for database URLs
- Separate configurations for dev, test, and prod
- Connection pooling configuration
- SSL settings for production

## Migration Strategy

### 1. Development Workflow
```
1. Modify SQLModel definitions
2. Generate migration script: `alembic revision --autogenerate -m "description"`
3. Review and edit migration script if needed
4. Apply migration locally: `alembic upgrade head`
5. Test functionality with new schema
6. Commit migration script to version control
```

### 2. Production Workflow
```
1. Deploy migration scripts with application code
2. Run migrations in staging environment
3. Verify migration success and data integrity
4. Deploy to production
5. Apply migrations: `alembic upgrade head`
6. Monitor application and database performance
```

## Migration Types

### 1. Schema Migrations
- Adding/removing/modifying columns
- Creating/dropping tables
- Adding/removing indexes
- Modifying constraints

### 2. Data Migrations
- Updating existing data
- Moving data between tables
- Backfilling new fields
- Cleanup operations

### 3. Hybrid Migrations
- Schema and data changes combined
- Complex refactoring operations
- Multi-step transformations

## Migration Best Practices

### 1. Writing Migrations
- Always provide both upgrade() and downgrade() methods
- Test migrations in both directions
- Handle data carefully during schema changes
- Use transaction-safe operations when possible

### 2. Migration Naming Convention
- Use descriptive names: `20231201_add_task_completion_field.py`
- Include date prefix for chronological ordering
- Describe the change clearly
- Use underscores to separate words

### 3. Migration Content Structure
```python
def upgrade():
    # Upgrading operations
    pass

def downgrade():
    # Downgrading operations
    pass
```

## Initial Migration (Phase 1)

### 1. Create Tasks Table
```python
def upgrade():
    op.create_table(
        'tasks',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=False, default=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['user_id'], ['auth_user.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # Create indexes
    op.create_index('idx_tasks_user_id', 'tasks', ['user_id'])
    op.create_index('idx_tasks_completed', 'tasks', ['completed'])
    op.create_index('idx_tasks_user_completed', 'tasks', ['user_id', 'completed'])

def downgrade():
    op.drop_index('idx_tasks_user_completed')
    op.drop_index('idx_tasks_completed')
    op.drop_index('idx_tasks_user_id')
    op.drop_table('tasks')
```

### 2. Update Timestamps Trigger (Optional)
```python
def upgrade():
    # Create trigger function to update timestamps
    op.execute("""
        CREATE OR REPLACE FUNCTION update_updated_at_column()
        RETURNS TRIGGER AS $$
        BEGIN
            NEW.updated_at = CURRENT_TIMESTAMP;
            RETURN NEW;
        END;
        $$ language 'plpgsql';
    """)

    # Apply trigger to tasks table
    op.execute("""
        CREATE TRIGGER update_tasks_updated_at
        BEFORE UPDATE ON tasks
        FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();
    """)

def downgrade():
    op.execute("DROP TRIGGER IF EXISTS update_tasks_updated_at ON tasks;")
    op.execute("DROP FUNCTION IF EXISTS update_updated_at_column();")
```

## Migration Safety

### 1. Safe Operations
- Adding columns with default values
- Adding indexes
- Adding tables
- Adding non-restrictive constraints

### 2. Potentially Dangerous Operations
- Dropping columns with data
- Dropping tables
- Removing NOT NULL constraints
- Changing column data types
- Large index creations

### 3. Migration Validation
- Run migrations on copy of production data
- Verify data integrity after migrations
- Test application functionality post-migration
- Have rollback plan ready

## Rollback Strategy

### 1. Automated Rollbacks
- Implement proper downgrade() functions
- Test rollback procedures before applying migrations
- Automated rollback on failed migrations
- Alerting for migration failures

### 2. Manual Intervention Points
- Data migrations requiring manual verification
- Complex schema changes
- Migration-dependent application updates
- Emergency rollback procedures

## Testing Migrations

### 1. Local Testing
- Test on clean database (migration from scratch)
- Test upgrading from previous versions
- Test downgrade operations
- Verify data integrity after migrations

### 2. Staging Testing
- Test with realistic dataset sizes
- Verify application functionality
- Performance testing of migration operations
- Load testing after schema changes

## Monitoring and Observability

### 1. Migration Tracking
- Log all migration operations
- Track migration timing and duration
- Monitor for failed migrations
- Alert on migration timeouts

### 2. Data Integrity Checks
- Verify foreign key constraints after migrations
- Check for orphaned records
- Validate data types and formats
- Monitor application errors post-migration

## Environment-Specific Considerations

### 1. Development
- Fast migration application
- Detailed logging
- Ability to recreate database from scratch
- Developer-friendly error messages

### 2. Staging
- Similar to production environment
- Comprehensive testing
- Performance validation
- Rollback testing

### 3. Production
- Zero-downtime migration considerations
- Backup before migration
- Rollback plan ready
- Coordinated deployment with application

## Migration Scripts Organization

### 1. Directory Structure
```
backend/
├── alembic/
│   ├── env.py              # Alembic environment
│   ├── script.py.mako      # Migration template
│   └── versions/           # Individual migration files
│       ├── 20231201_initial_schema.py
│       ├── 20231202_add_completion_field.py
│       └── ...
```

### 2. Migration File Template
```python
"""%(heading)s

Revision ID: %(rev)s
Revises: %(down_revision)s
Create Date: %(create_date)s

"""
from alembic import op
import sqlalchemy as sa
%(imports)s

# revision identifiers
revision = %(repr)s
down_revision = %(down_revision)s
branch_labels = %(branch_labels)s
depends_on = %(depends_on)s


def upgrade():
    %(upgrades)s


def downgrade():
    %(downgrades)s
```

## Common Migration Patterns

### 1. Adding Nullable Columns
```python
def upgrade():
    op.add_column('tasks', sa.Column('priority', sa.Integer(), nullable=True))

def downgrade():
    op.drop_column('tasks', 'priority')
```

### 2. Adding Non-Nullable Columns with Defaults
```python
def upgrade():
    op.add_column('tasks', sa.Column('priority', sa.Integer(), nullable=False, default=1))

def downgrade():
    op.drop_column('tasks', 'priority')
```

### 3. Renaming Columns
```python
def upgrade():
    op.alter_column('tasks', 'old_column', new_column_name='new_column')

def downgrade():
    op.alter_column('tasks', 'new_column', new_column_name='old_column')
```

### 4. Adding Foreign Key Constraints
```python
def upgrade():
    op.create_foreign_key('fk_tasks_user', 'tasks', 'auth_user', ['user_id'], ['id'], ondelete='CASCADE')

def downgrade():
    op.drop_constraint('fk_tasks_user', 'tasks', type_='foreignkey')
```

This migration strategy ensures safe, reliable database schema evolution while maintaining data integrity and minimizing downtime.