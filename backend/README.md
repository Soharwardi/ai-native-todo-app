# AI-Native Todo Application - Backend

This is the FastAPI backend for the AI-Native Todo Application, part of a spec-driven, full-stack application that evolves from a console app to a cloud-native, AI-powered system.

## Overview

The backend is built with:
- FastAPI for the web framework
- SQLModel for ORM and database modeling
- PostgreSQL (Neon) for the database
- JWT for authentication
- Pydantic for data validation

## Features

- Secure REST API with JWT authentication
- User management (register, login, profile)
- Task management (CRUD operations)
- Database integration with PostgreSQL
- Comprehensive API documentation with Swagger UI
- Input validation and error handling

## Project Structure

```
backend/
├── app/                    # Application code
│   ├── models/             # Database models (SQLModel)
│   ├── schemas/            # Pydantic schemas for API validation
│   ├── database/           # Database configuration and utilities
│   ├── api/                # API route definitions
│   ├── core/               # Core utilities (config, security)
│   └── utils/              # Utility functions
├── main.py                 # Main application entry point
└── requirements.txt        # Python dependencies
```

## API Endpoints

### Authentication Endpoints
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Authenticate user and return JWT token
- `GET /api/auth/profile` - Get authenticated user profile

### Task Management Endpoints
- `GET /api/tasks` - Get all tasks for authenticated user
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/{task_id}` - Get a specific task
- `PUT /api/tasks/{task_id}` - Update a task
- `PATCH /api/tasks/{task_id}` - Partially update a task
- `DELETE /api/tasks/{task_id}` - Delete a task

## Getting Started

### Prerequisites

- Python 3.13+
- PostgreSQL database (or Neon PostgreSQL)

### Installation

1. Clone the repository
2. Navigate to the `backend` directory
3. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the backend directory:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
DEBUG=True
```

### Running the Server

```bash
python main.py
```

The application will be available at http://localhost:8000

You can access the interactive API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Database Models

- `User` - Represents application users with authentication data
- `Task` - Represents todo tasks linked to users

## Security

- Passwords are hashed using bcrypt
- JWT tokens for authentication
- All endpoints (except auth) require valid JWT token
- Users can only access their own data

## Next Steps

- Add more sophisticated error handling
- Implement rate limiting
- Add more comprehensive tests
- Add database migration support with Alembic
- Implement refresh token functionality
- Add more advanced filtering and pagination options
- Implement event-driven architecture (Phase V)