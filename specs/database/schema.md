# Database Schema Specification - Phase II

## Purpose
Define the database schema for the Full-Stack Web Application using Neon PostgreSQL with SQLModel. This specification ensures proper data modeling for user authentication and task management with multi-user support.

## Database Technology
- **Database**: Neon PostgreSQL (PostgreSQL 15+)
- **ORM**: SQLModel (SQLAlchemy + Pydantic)
- **Connection**: Connection pooling and SSL encryption

## Database Tables

### 1. Users Table
**Table Name**: `users`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique user identifier |
| email | VARCHAR(255) | NOT NULL, UNIQUE, INDEX | User's email address |
| name | VARCHAR(100) | NOT NULL | User's full name |
| password_hash | VARCHAR(255) | NOT NULL | Hashed password using bcrypt |
| created_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Account creation timestamp |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT NOW() ON UPDATE | Last modification timestamp |
| is_active | BOOLEAN | NOT NULL, DEFAULT TRUE | Account active status |
| email_verified | BOOLEAN | NOT NULL, DEFAULT FALSE | Email verification status |

**Indexes**:
- `idx_users_email` on `email` column (for authentication)
- `idx_users_created_at` on `created_at` column (for sorting)

**Foreign Key Relationships**: None

### 2. Tasks Table
**Table Name**: `tasks`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique task identifier |
| user_id | INTEGER | NOT NULL, FOREIGN KEY | Reference to user who owns the task |
| description | TEXT | NOT NULL | Task description (up to 500 characters) |
| completed | BOOLEAN | NOT NULL, DEFAULT FALSE | Task completion status |
| created_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Task creation timestamp |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT NOW() ON UPDATE | Last modification timestamp |

**Indexes**:
- `idx_tasks_user_id` on `user_id` column (for user-specific queries)
- `idx_tasks_completed` on `completed` column (for filtering)
- `idx_tasks_user_completed` on `user_id` and `completed` (composite index for user tasks filtering)
- `idx_tasks_created_at` on `created_at` column (for sorting)

**Foreign Key Relationships**:
- `user_id` references `users.id` with CASCADE delete (if user is deleted, all their tasks are deleted)

## SQL Schema Definition

```sql
-- Create users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    email_verified BOOLEAN NOT NULL DEFAULT FALSE
);

-- Create tasks table
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    description TEXT NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Create indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);
CREATE INDEX idx_tasks_created_at ON tasks(created_at);

-- Create trigger to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at 
    BEFORE UPDATE ON users 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_tasks_updated_at 
    BEFORE UPDATE ON tasks 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();
```

## SQLModel Entity Definitions

### User Model
```python
from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional
from datetime import datetime

class UserBase(SQLModel):
    email: str = Field(unique=True, nullable=False, max_length=255)
    name: str = Field(nullable=False, max_length=100)
    is_active: bool = Field(default=True)
    email_verified: bool = Field(default=False)

class User(UserBase, table=True):
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    password_hash: str = Field(nullable=False, max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to tasks
    tasks: List["Task"] = Relationship(back_populates="user")

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int
    created_at: datetime

class UserUpdate(SQLModel):
    name: Optional[str] = None
    email: Optional[str] = None
```

### Task Model
```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime

class TaskBase(SQLModel):
    description: str = Field(nullable=False, max_length=500)
    completed: bool = Field(default=False)

class Task(TaskBase, table=True):
    __tablename__ = "tasks"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(default=None, foreign_key="users.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to user
    user: Optional[User] = Relationship(back_populates="tasks")

class TaskCreate(TaskBase):
    pass

class TaskRead(TaskBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

class TaskUpdate(SQLModel):
    description: Optional[str] = None
    completed: Optional[bool] = None
```

## Data Validation Requirements
- User email must be valid email format
- User password must be properly hashed before storage
- Task description must be 1-500 characters
- Task completed status defaults to false
- All timestamps are stored in UTC
- User ID foreign key ensures referential integrity

## Security Considerations
- Passwords must never be stored in plain text
- Use bcrypt or similar for password hashing
- Apply proper access controls at the application level
- Encrypt sensitive data in transit
- Use parameterized queries to prevent SQL injection
- Implement proper user authentication and authorization

## Performance Considerations
- Proper indexing for common query patterns
- Connection pooling for database connections
- Pagination for large result sets
- Efficient queries with proper JOINs
- Consider read replicas for read-heavy operations

## Migration Strategy
- Use Alembic for database migrations
- Version control all schema changes
- Plan for zero-downtime deployments
- Backup strategy before migrations
- Test migrations in staging environment

## Implementation Requirements
- Use SQLModel for all database interactions
- Implement proper connection pooling
- Handle database transactions appropriately
- Include proper error handling for database operations
- Implement soft delete if needed for audit trails
- Ensure proper data validation at the model level