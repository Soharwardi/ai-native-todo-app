# REST API Endpoints Specification - Phase II

## Purpose
Define the REST API endpoints for the Full-Stack Web Application. This specification covers secure API endpoints that follow JWT authentication requirements and ensure users can only access their own tasks.

## API Base Path
All endpoints are under `/api/` path as specified in the architecture requirements.

## Authentication Requirements
- All endpoints require JWT authentication in the Authorization header
- Format: `Authorization: Bearer <jwt_token>`
- Unauthorized requests return 401 status code
- Users can only access/modify their own tasks

## API Endpoints

### Task Management Endpoints

#### 1. GET /api/tasks
- **Purpose**: Retrieve all tasks for the authenticated user
- **Authentication**: Required (JWT)
- **Request**: No request body
- **Query Parameters**:
  - `status` (optional): "all", "completed", "incomplete" (default: "all")
  - `limit` (optional): Number of tasks to return (default: 50, max: 100)
  - `offset` (optional): Number of tasks to skip for pagination (default: 0)
- **Response**: 200 OK with array of task objects
- **Response Body**:
```json
{
  "tasks": [
    {
      "id": 1,
      "description": "Buy groceries",
      "completed": false,
      "created_at": "2023-10-15T10:30:00Z",
      "updated_at": "2023-10-15T10:30:00Z",
      "user_id": 1
    }
  ],
  "total": 1,
  "limit": 50,
  "offset": 0
}
```

#### 2. POST /api/tasks
- **Purpose**: Create a new task for the authenticated user
- **Authentication**: Required (JWT)
- **Request Body**:
```json
{
  "description": "Task description here",
  "completed": false
}
```
- **Validation**:
  - Description must be 1-500 characters
  - Completed field defaults to false if not provided
  - Description cannot be empty or whitespace only
- **Response**: 201 Created with created task object
- **Response Body**:
```json
{
  "id": 1,
  "description": "Task description here",
  "completed": false,
  "created_at": "2023-10-15T10:30:00Z",
  "updated_at": "2023-10-15T10:30:00Z",
  "user_id": 1
}
```

#### 3. GET /api/tasks/{task_id}
- **Purpose**: Retrieve a specific task by ID
- **Authentication**: Required (JWT)
- **Path Parameter**: `task_id` - integer ID of the task
- **Response**: 200 OK with task object
- **Response Body**:
```json
{
  "id": 1,
  "description": "Task description here",
  "completed": false,
  "created_at": "2023-10-15T10:30:00Z",
  "updated_at": "2023-10-15T10:30:00Z",
  "user_id": 1
}
```
- **Error Response**: 404 Not Found if task doesn't exist or doesn't belong to user

#### 4. PUT /api/tasks/{task_id}
- **Purpose**: Update an existing task
- **Authentication**: Required (JWT)
- **Path Parameter**: `task_id` - integer ID of the task
- **Request Body**:
```json
{
  "description": "Updated task description",
  "completed": true
}
```
- **Validation**:
  - Description must be 1-500 characters if provided
  - Description cannot be empty or whitespace only
  - Task must belong to authenticated user
- **Response**: 200 OK with updated task object
- **Response Body**:
```json
{
  "id": 1,
  "description": "Updated task description",
  "completed": true,
  "created_at": "2023-10-15T10:30:00Z",
  "updated_at": "2023-10-15T11:45:00Z",
  "user_id": 1
}
```
- **Error Response**: 404 Not Found if task doesn't exist or doesn't belong to user

#### 5. PATCH /api/tasks/{task_id}
- **Purpose**: Partially update an existing task
- **Authentication**: Required (JWT)
- **Path Parameter**: `task_id` - integer ID of the task
- **Request Body** (at least one field required):
```json
{
  "description": "Updated task description",
  "completed": true
}
```
- **Validation**:
  - If description is provided, must be 1-500 characters
  - If description is provided, cannot be empty or whitespace only
  - Task must belong to authenticated user
- **Response**: 200 OK with updated task object
- **Response Body**:
```json
{
  "id": 1,
  "description": "Updated task description",
  "completed": true,
  "created_at": "2023-10-15T10:30:00Z",
  "updated_at": "2023-10-15T11:45:00Z",
  "user_id": 1
}
```
- **Error Response**: 404 Not Found if task doesn't exist or doesn't belong to user

#### 6. DELETE /api/tasks/{task_id}
- **Purpose**: Delete a specific task
- **Authentication**: Required (JWT)
- **Path Parameter**: `task_id` - integer ID of the task
- **Response**: 204 No Content on successful deletion
- **Error Response**: 404 Not Found if task doesn't exist or doesn't belong to user

### User Management Endpoints

#### 7. POST /api/auth/register
- **Purpose**: Register a new user
- **Authentication**: Not required
- **Request Body**:
```json
{
  "email": "user@example.com",
  "password": "secure_password_123",
  "name": "John Doe"
}
```
- **Validation**:
  - Email must be valid email format
  - Password must be at least 8 characters with at least one uppercase, lowercase, number, and special character
  - Name must be 1-100 characters
  - Email must be unique
- **Response**: 201 Created with user object and JWT token
- **Response Body**:
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2023-10-15T10:30:00Z"
  },
  "token": "jwt_token_here"
}
```

#### 8. POST /api/auth/login
- **Purpose**: Authenticate user and return JWT token
- **Authentication**: Not required
- **Request Body**:
```json
{
  "email": "user@example.com",
  "password": "secure_password_123"
}
```
- **Response**: 200 OK with user object and JWT token
- **Response Body**:
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2023-10-15T10:30:00Z"
  },
  "token": "jwt_token_here"
}
```
- **Error Response**: 401 Unauthorized for invalid credentials

#### 9. GET /api/auth/profile
- **Purpose**: Get authenticated user profile
- **Authentication**: Required (JWT)
- **Response**: 200 OK with user object
- **Response Body**:
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2023-10-15T10:30:00Z",
  "updated_at": "2023-10-15T10:30:00Z"
}
```

## Error Response Format
All error responses follow this format:
```json
{
  "error": {
    "message": "Descriptive error message",
    "code": "ERROR_CODE",
    "details": "Additional details if applicable"
  }
}
```

## Common HTTP Status Codes
- 200 OK: Successful request with response body
- 201 Created: Successful creation of resource
- 204 No Content: Successful request with no response body
- 400 Bad Request: Invalid request format or validation error
- 401 Unauthorized: Authentication required or invalid
- 403 Forbidden: Valid authentication but insufficient permissions
- 404 Not Found: Resource not found
- 422 Unprocessable Entity: Validation error
- 500 Internal Server Error: Server error

## Security Requirements
- All API requests must use HTTPS in production
- Rate limiting: Maximum 1000 requests per hour per IP
- JWT tokens expire after 24 hours
- Refresh tokens available for extended sessions
- Passwords must be hashed using bcrypt or similar
- Input sanitization for all user inputs

## Implementation Requirements
- Use FastAPI framework
- Implement JWT authentication middleware
- Use SQLModel for database operations
- Connect to Neon PostgreSQL database
- Ensure all endpoints are properly documented with OpenAPI
- Implement proper error handling and logging
- Add request validation using Pydantic models