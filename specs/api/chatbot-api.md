# Chatbot API Specification - Phase III

## Purpose
Define the API endpoints for the AI-Powered Todo Chatbot frontend. This specification covers the chat interface, conversation management, and integration with MCP tools for AI-driven task management.

## Architecture Overview
- Frontend: OpenAI ChatKit for chat interface
- Backend: FastAPI with OpenAI Agents SDK integration
- MCP: Official MCP SDK for tool integration
- Database: Conversation history stored in PostgreSQL
- Authentication: JWT tokens for user session management

## API Base Path
All endpoints are under `/api/chat/` path for chat-specific functionality.

## Authentication Requirements
- All chat endpoints require JWT authentication
- Format: `Authorization: Bearer <jwt_token>`
- Unauthorized requests return 401 status code
- Users can only access their own conversation history

## API Endpoints

### 1. POST /api/chat/messages
- **Purpose**: Send a message to the AI chatbot and receive a response
- **Authentication**: Required (JWT)
- **Request Body**:
```json
{
  "message": "I need to add a task to buy groceries",
  "conversation_id": "optional-conversation-id"
}
```
- **Response**: 200 OK with chat response and conversation context
- **Response Body**:
```json
{
  "conversation_id": "unique-conversation-id",
  "message": "I've added the task 'buy groceries' to your list.",
  "timestamp": "2023-10-15T10:30:00Z",
  "sender": "assistant",
  "tool_calls": [
    {
      "name": "add_task",
      "arguments": {
        "description": "buy groceries",
        "completed": false
      },
      "result": {
        "success": true,
        "task": {
          "id": 1,
          "description": "buy groceries",
          "completed": false,
          "created_at": "2023-10-15T10:30:00Z",
          "updated_at": "2023-10-15T10:30:00Z",
          "user_id": 1
        }
      }
    }
  ]
}
```
- **Validation**:
  - Message must be 1-1000 characters
  - Message cannot be empty or whitespace only
  - conversation_id must be a valid UUID if provided

### 2. GET /api/chat/conversations
- **Purpose**: Retrieve list of user's conversation history
- **Authentication**: Required (JWT)
- **Query Parameters**:
  - `limit` (optional): Number of conversations to return (default: 20, max: 100)
  - `offset` (optional): Number of conversations to skip for pagination (default: 0)
- **Response**: 200 OK with list of conversations
- **Response Body**:
```json
{
  "conversations": [
    {
      "id": "conversation-uuid-1",
      "title": "Task management conversation",
      "created_at": "2023-10-15T10:30:00Z",
      "updated_at": "2023-10-15T11:45:00Z",
      "last_message": "I've added the task 'buy groceries' to your list."
    }
  ],
  "total": 1,
  "limit": 20,
  "offset": 0
}
```

### 3. GET /api/chat/conversations/{conversation_id}
- **Purpose**: Retrieve specific conversation history
- **Authentication**: Required (JWT)
- **Path Parameter**: `conversation_id` - UUID of the conversation
- **Query Parameters**:
  - `limit` (optional): Number of messages to return (default: 50, max: 200)
  - `offset` (optional): Number of messages to skip for pagination (default: 0)
- **Response**: 200 OK with conversation messages
- **Response Body**:
```json
{
  "conversation": {
    "id": "conversation-uuid-1",
    "title": "Task management conversation",
    "created_at": "2023-10-15T10:30:00Z",
    "updated_at": "2023-10-15T11:45:00Z"
  },
  "messages": [
    {
      "id": "message-uuid-1",
      "content": "I need to add a task to buy groceries",
      "sender": "user",
      "timestamp": "2023-10-15T10:30:00Z"
    },
    {
      "id": "message-uuid-2",
      "content": "I've added the task 'buy groceries' to your list.",
      "sender": "assistant",
      "timestamp": "2023-10-15T10:30:00Z",
      "tool_calls": [
        {
          "name": "add_task",
          "arguments": {
            "description": "buy groceries",
            "completed": false
          },
          "result": {
            "success": true,
            "task": {
              "id": 1,
              "description": "buy groceries",
              "completed": false,
              "created_at": "2023-10-15T10:30:00Z",
              "updated_at": "2023-10-15T10:30:00Z",
              "user_id": 1
            }
          }
        }
      ]
    }
  ],
  "total_messages": 2,
  "limit": 50,
  "offset": 0
}
```
- **Error Response**: 404 Not Found if conversation doesn't exist or doesn't belong to user

### 4. DELETE /api/chat/conversations/{conversation_id}
- **Purpose**: Delete a specific conversation
- **Authentication**: Required (JWT)
- **Path Parameter**: `conversation_id` - UUID of the conversation
- **Response**: 204 No Content on successful deletion
- **Error Response**: 404 Not Found if conversation doesn't exist or doesn't belong to user

### 5. POST /api/chat/conversations
- **Purpose**: Create a new conversation
- **Authentication**: Required (JWT)
- **Request Body**:
```json
{
  "title": "New task management session"
}
```
- **Response**: 201 Created with new conversation object
- **Response Body**:
```json
{
  "id": "new-conversation-uuid",
  "title": "New task management session",
  "created_at": "2023-10-15T10:30:00Z",
  "updated_at": "2023-10-15T10:30:00Z"
}
```

### 6. GET /api/chat/tasks
- **Purpose**: Get user's tasks through the chatbot API (alternative to direct task API)
- **Authentication**: Required (JWT)
- **Query Parameters** (same as task API):
  - `status` (optional): "all", "completed", "incomplete" (default: "all")
  - `limit` (optional): Number of tasks to return (default: 50, max: 100)
  - `offset` (optional): Number of tasks to skip for pagination (default: 0)
- **Response**: 200 OK with array of task objects
- **Response Body** (same as task API response)

## AI Agent Integration Endpoints

### 7. POST /api/chat/agent/process
- **Purpose**: Process a user message through the AI agent with MCP tool integration
- **Authentication**: Required (JWT)
- **Request Body**:
```json
{
  "message": "Reschedule my meeting with John to tomorrow at 3pm",
  "conversation_id": "optional-conversation-id"
}
```
- **Response**: 200 OK with agent response and tool execution results
- **Response Body**:
```json
{
  "conversation_id": "unique-conversation-id",
  "response": "I've processed your request to reschedule the meeting with John.",
  "timestamp": "2023-10-15T10:30:00Z",
  "agent_actions": [
    {
      "action": "search_tasks",
      "parameters": {
        "description": "meeting with John"
      },
      "result": {
        "tasks_found": [
          {
            "id": 1,
            "description": "meeting with John at 2pm today",
            "completed": false,
            "created_at": "2023-10-14T10:30:00Z",
            "updated_at": "2023-10-14T10:30:00Z",
            "user_id": 1
          }
        ]
      }
    },
    {
      "action": "update_task",
      "parameters": {
        "task_id": 1,
        "description": "meeting with John tomorrow at 3pm"
      },
      "result": {
        "success": true,
        "task": {
          "id": 1,
          "description": "meeting with John tomorrow at 3pm",
          "completed": false,
          "created_at": "2023-10-14T10:30:00Z",
          "updated_at": "2023-10-15T10:30:00Z",
          "user_id": 1
        }
      }
    }
  ]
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
- Rate limiting: Maximum 100 requests per hour per user for chat endpoints
- JWT tokens expire after 24 hours
- Passwords must be hashed using bcrypt or similar
- Input sanitization for all user inputs
- MCP tool validation to prevent unauthorized database access

## Performance Requirements
- Chat response time under 3 seconds
- Conversation history loading under 1 second
- Efficient database queries with proper indexing
- Caching for frequently accessed data
- Connection pooling for database operations

## Data Models

### Conversation Model
- `id`: UUID (primary key)
- `user_id`: Integer (foreign key to users table)
- `title`: String (conversation title)
- `created_at`: DateTime
- `updated_at`: DateTime

### Message Model
- `id`: UUID (primary key)
- `conversation_id`: UUID (foreign key to conversations table)
- `content`: Text (message content)
- `sender`: String ("user" or "assistant")
- `timestamp`: DateTime
- `tool_calls`: JSON (optional, for assistant messages with tool executions)

## Implementation Requirements
- Use FastAPI for the backend API
- Implement OpenAI Agents SDK for AI processing
- Integrate with MCP tools as specified in `mcp-tools.md`
- Use the same database models as the main application
- Implement proper authentication middleware
- Add comprehensive logging for debugging
- Include proper error handling and validation
- Ensure conversation history is properly stored and retrieved
- Implement proper cleanup for old conversations if needed