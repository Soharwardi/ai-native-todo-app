# MCP Tools Specification - Phase III

## Purpose
Define the Model Context Protocol (MCP) tools for the AI-Powered Todo Chatbot. This specification ensures AI agents can interact with the todo system through standardized tools without direct database access.

## Architecture Overview
- AI agents interact with the system through MCP tools
- MCP tools perform CRUD operations on the backend
- Chat endpoint remains stateless
- Conversation history stored in the database
- MCP tools are separate from the main application API

## MCP Tools Specification

### 1. add_task Tool
- **Purpose**: Create a new task via natural language input
- **Tool Name**: `add_task`
- **Description**: Adds a new task to the authenticated user's task list
- **Parameters**:
  - `description` (string, required): The task description
  - `completed` (boolean, optional, default: false): Whether the task is initially completed
- **Example Usage**:
```json
{
  "name": "add_task",
  "arguments": {
    "description": "Buy groceries for the week",
    "completed": false
  }
}
```
- **Response**:
```json
{
  "success": true,
  "task": {
    "id": 1,
    "description": "Buy groceries for the week",
    "completed": false,
    "created_at": "2023-10-15T10:30:00Z",
    "updated_at": "2023-10-15T10:30:00Z",
    "user_id": 1
  },
  "message": "Task 'Buy groceries for the week' added successfully"
}
```
- **Error Response**:
```json
{
  "success": false,
  "error": "Task description cannot be empty",
  "message": "Failed to add task: Task description cannot be empty"
}
```

### 2. list_tasks Tool
- **Purpose**: Retrieve all tasks for the authenticated user
- **Tool Name**: `list_tasks`
- **Description**: Returns all tasks for the current user with optional filtering
- **Parameters**:
  - `status_filter` (string, optional, default: "all"): Filter by task status ("all", "completed", "incomplete")
  - `limit` (integer, optional, default: 50): Maximum number of tasks to return
  - `offset` (integer, optional, default: 0): Number of tasks to skip for pagination
- **Example Usage**:
```json
{
  "name": "list_tasks",
  "arguments": {
    "status_filter": "incomplete",
    "limit": 10
  }
}
```
- **Response**:
```json
{
  "success": true,
  "tasks": [
    {
      "id": 1,
      "description": "Buy groceries for the week",
      "completed": false,
      "created_at": "2023-10-15T10:30:00Z",
      "updated_at": "2023-10-15T10:30:00Z",
      "user_id": 1
    },
    {
      "id": 2,
      "description": "Finish project proposal",
      "completed": false,
      "created_at": "2023-10-15T09:15:00Z",
      "updated_at": "2023-10-15T09:15:00Z",
      "user_id": 1
    }
  ],
  "total": 2,
  "message": "Retrieved 2 incomplete tasks"
}
```
- **Error Response**:
```json
{
  "success": false,
  "error": "Invalid status filter value",
  "message": "Failed to list tasks: Invalid status filter value"
}
```

### 3. update_task Tool
- **Purpose**: Update an existing task's description
- **Tool Name**: `update_task`
- **Description**: Updates the description of an existing task
- **Parameters**:
  - `task_id` (integer, required): The ID of the task to update
  - `description` (string, required): The new task description
- **Example Usage**:
```json
{
  "name": "update_task",
  "arguments": {
    "task_id": 1,
    "description": "Buy groceries and household items for the week"
  }
}
```
- **Response**:
```json
{
  "success": true,
  "task": {
    "id": 1,
    "description": "Buy groceries and household items for the week",
    "completed": false,
    "created_at": "2023-10-15T10:30:00Z",
    "updated_at": "2023-10-15T11:45:00Z",
    "user_id": 1
  },
  "message": "Task 1 updated successfully"
}
```
- **Error Response**:
```json
{
  "success": false,
  "error": "Task not found",
  "message": "Failed to update task: Task with ID 1 not found"
}
```

### 4. complete_task Tool
- **Purpose**: Mark a task as complete or incomplete
- **Tool Name**: `complete_task`
- **Description**: Toggles or sets the completion status of a task
- **Parameters**:
  - `task_id` (integer, required): The ID of the task to update
  - `completed` (boolean, required): The new completion status
- **Example Usage**:
```json
{
  "name": "complete_task",
  "arguments": {
    "task_id": 1,
    "completed": true
  }
}
```
- **Response**:
```json
{
  "success": true,
  "task": {
    "id": 1,
    "description": "Buy groceries and household items for the week",
    "completed": true,
    "created_at": "2023-10-15T10:30:00Z",
    "updated_at": "2023-10-15T12:30:00Z",
    "user_id": 1
  },
  "message": "Task 1 marked as complete"
}
```
- **Error Response**:
```json
{
  "success": false,
  "error": "Task not found",
  "message": "Failed to complete task: Task with ID 1 not found"
}
```

### 5. delete_task Tool
- **Purpose**: Remove a task from the user's list
- **Tool Name**: `delete_task`
- **Description**: Deletes a specific task
- **Parameters**:
  - `task_id` (integer, required): The ID of the task to delete
- **Example Usage**:
```json
{
  "name": "delete_task",
  "arguments": {
    "task_id": 1
  }
}
```
- **Response**:
```json
{
  "success": true,
  "message": "Task 1 deleted successfully"
}
```
- **Error Response**:
```json
{
  "success": false,
  "error": "Task not found",
  "message": "Failed to delete task: Task with ID 1 not found"
}
```

## MCP Tool Implementation Requirements

### Security Requirements
- All MCP tools must validate user authentication
- Users can only access/modify their own tasks
- Input validation for all parameters
- Rate limiting to prevent abuse
- Proper error handling without exposing system details

### Performance Requirements
- MCP tools should respond within 2 seconds
- Efficient database queries
- Proper indexing for common operations
- Caching for frequently accessed data if needed

### Error Handling
- Consistent error response format
- Descriptive error messages for AI consumption
- No sensitive information in error messages
- Proper HTTP status codes when applicable

### Integration Requirements
- MCP tools must communicate with the existing backend API
- Tools should use the same database models as the main application
- Authentication tokens must be properly validated
- All existing business logic should be reused

## AI Agent Integration

### Natural Language Processing
- AI agents should parse natural language to determine appropriate MCP tool
- Handle ambiguous or complex user requests
- Provide natural language responses based on tool results

### Example Conversations
```
User: "I need to add a task to buy milk"
AI Agent: (uses add_task tool with description "buy milk")
AI Response: "I've added the task 'buy milk' to your list."

User: "What do I need to do today?"
AI Agent: (uses list_tasks tool with status_filter "incomplete")
AI Response: "You have 3 incomplete tasks: buy milk, call mom, finish report."

User: "Mark the milk task as done"
AI Agent: (uses list_tasks to find the milk task ID, then complete_task)
AI Response: "I've marked 'buy milk' as completed."
```

## Implementation Architecture

### MCP Server
- Separate service using Official MCP SDK
- Connects to the same database as the main application
- Validates user authentication tokens
- Implements the specified tools
- Maintains conversation context if needed

### Tool Execution Flow
1. AI agent determines appropriate tool and parameters
2. MCP server receives tool request with user context
3. Server validates authentication and authorization
4. Server executes the appropriate database operation
5. Server returns structured response to AI agent
6. AI agent formats response in natural language

## Testing Requirements
- Unit tests for each MCP tool
- Integration tests with authentication
- Error condition testing
- Performance testing for response times
- Security testing for unauthorized access

This MCP tools specification enables AI agents to control the todo system through standardized interfaces while maintaining security and data integrity.