"""Chatbot API Endpoints"""

from datetime import datetime
from typing import List, Optional
from uuid import uuid4
import json
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from ...models.user import User
from ...models.task import Task
from ...database.database import get_session
from ...api.dependencies import CurrentUserDep
from ..dependencies import SessionDep
from ...core.security import decode_access_token
from ....mcp_server.core.mcp_server import execute_mcp_tool


router = APIRouter()


@router.post("/messages")
async def send_message(
    message_data: dict,
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep)
):
    """Send a message to the AI chatbot and receive a response."""
    message = message_data.get("message", "")
    conversation_id = message_data.get("conversation_id")
    
    # Validate input
    if not message or not message.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message cannot be empty"
        )
    
    if len(message) > 1000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message too long (max 1000 characters)"
        )
    
    # For now, we'll simulate AI processing by parsing the message for task-related commands
    # In a real implementation, this would connect to an AI agent
    response = await process_message_with_ai(message, current_user.id, db)
    
    # Create a mock conversation ID if not provided
    if not conversation_id:
        conversation_id = str(uuid4())
    
    # Return the response
    return {
        "conversation_id": conversation_id,
        "message": response["response"],
        "timestamp": datetime.utcnow().isoformat(),
        "sender": "assistant",
        "tool_calls": response.get("tool_calls", [])
    }


@router.get("/conversations")
def get_conversations(
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep),
    limit: int = 20,
    offset: int = 0
):
    """Retrieve list of user's conversation history."""
    # In a real implementation, this would query a conversations table
    # For now, we'll return a mock response
    return {
        "conversations": [],
        "total": 0,
        "limit": limit,
        "offset": offset
    }


@router.get("/conversations/{conversation_id}")
def get_conversation(
    conversation_id: str,
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep),
    limit: int = 50,
    offset: int = 0
):
    """Retrieve specific conversation history."""
    # In a real implementation, this would query a messages table
    # For now, we'll return a mock response
    return {
        "conversation": {
            "id": conversation_id,
            "title": f"Conversation {conversation_id[:8]}",
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        },
        "messages": [],
        "total_messages": 0,
        "limit": limit,
        "offset": offset
    }


@router.delete("/conversations/{conversation_id}")
def delete_conversation(
    conversation_id: str,
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep)
):
    """Delete a specific conversation."""
    # In a real implementation, this would delete from conversations/messages tables
    # For now, we'll just return success
    return {"message": "Conversation deleted successfully"}


@router.post("/conversations")
def create_conversation(
    conversation_data: dict,
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep)
):
    """Create a new conversation."""
    title = conversation_data.get("title", f"New conversation {datetime.utcnow().isoformat()}")
    
    # In a real implementation, this would create in conversations table
    # For now, we'll return a mock conversation
    return {
        "id": str(uuid4()),
        "title": title,
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }


@router.get("/tasks")
def get_user_tasks(
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep),
    status: str = "all",
    limit: int = 50,
    offset: int = 0
):
    """Get user's tasks through the chatbot API (alternative to direct task API)."""
    from ..tasks import get_tasks
    # This reuses the existing tasks API logic
    return get_tasks(db, current_user, offset, limit, status)


@router.post("/agent/process")
async def process_message_with_agent(
    message_data: dict,
    current_user: User = Depends(CurrentUserDep),
    db: Session = Depends(SessionDep)
):
    """Process a user message through the AI agent with MCP tool integration."""
    message = message_data.get("message", "")
    conversation_id = message_data.get("conversation_id")
    
    # Validate input
    if not message or not message.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message cannot be empty"
        )
    
    # Create a mock conversation ID if not provided
    if not conversation_id:
        conversation_id = str(uuid4())
    
    # For now, we'll simulate AI processing by parsing the message for task-related commands
    # In a real implementation, this would connect to an OpenAI agent
    response = await process_message_with_ai(message, current_user.id, db)
    
    return {
        "conversation_id": conversation_id,
        "response": response["response"],
        "timestamp": datetime.utcnow().isoformat(),
        "agent_actions": response.get("agent_actions", [])
    }


async def process_message_with_ai(message: str, user_id: int, db: Session) -> dict:
    """
    Process a message with AI logic and execute appropriate MCP tools.
    This is a simplified simulation - in a real implementation, this would connect
    to an OpenAI agent that uses the MCP tools.
    """
    message_lower = message.lower()
    token = "mock_token"  # In real implementation, this would be a proper JWT
    
    # Simple rule-based parsing to determine which tool to use
    if any(word in message_lower for word in ["add", "create", "new", "make"]):
        # Extract task description (simple approach)
        # In real implementation, an AI agent would parse this more intelligently
        words = message.split()
        description = " ".join(words[1:]) if len(words) > 1 else message.replace("add", "").replace("create", "").strip()
        
        if description:
            # Execute add_task tool
            result = execute_mcp_tool(
                token=token,
                tool_name="add_task",
                arguments={"description": description},
                db=db
            )
            
            return {
                "response": result.get("message", "Task processed successfully"),
                "tool_calls": [result] if result.get("success") else [],
                "agent_actions": [{
                    "action": "add_task",
                    "parameters": {"description": description},
                    "result": result
                }]
            }
    
    elif any(word in message_lower for word in ["list", "show", "view", "all", "tasks", "todo"]):
        # Execute list_tasks tool
        result = execute_mcp_tool(
            token=token,
            tool_name="list_tasks",
            arguments={"status_filter": "all"},
            db=db
        )
        
        if result.get("success"):
            task_descriptions = [task["description"] for task in result.get("tasks", [])]
            if task_descriptions:
                response = f"You have {len(task_descriptions)} tasks: {', '.join(task_descriptions[:5])}"
                if len(task_descriptions) > 5:
                    response += f" and {len(task_descriptions) - 5} more tasks"
            else:
                response = "You have no tasks at the moment."
        else:
            response = result.get("message", "Could not retrieve tasks")
        
        return {
            "response": response,
            "tool_calls": [result] if result.get("success") else [],
            "agent_actions": [{
                "action": "list_tasks",
                "parameters": {"status_filter": "all"},
                "result": result
            }]
        }
    
    elif any(word in message_lower for word in ["complete", "done", "finish", "completed"]):
        # For simplicity, assume the user wants to complete the first incomplete task
        # In real implementation, an AI agent would parse this more intelligently
        list_result = execute_mcp_tool(
            token=token,
            tool_name="list_tasks",
            arguments={"status_filter": "incomplete"},
            db=db
        )
        
        if list_result.get("success") and list_result.get("tasks"):
            task_to_complete = list_result["tasks"][0]
            complete_result = execute_mcp_tool(
                token=token,
                tool_name="complete_task",
                arguments={"task_id": task_to_complete["id"], "completed": True},
                db=db
            )
            
            return {
                "response": complete_result.get("message", "Task completed"),
                "tool_calls": [list_result, complete_result],
                "agent_actions": [
                    {
                        "action": "list_tasks",
                        "parameters": {"status_filter": "incomplete"},
                        "result": list_result
                    },
                    {
                        "action": "complete_task",
                        "parameters": {"task_id": task_to_complete["id"], "completed": True},
                        "result": complete_result
                    }
                ]
            }
        else:
            return {
                "response": "No incomplete tasks found to complete.",
                "tool_calls": [list_result] if "list_result" in locals() else [],
                "agent_actions": [{
                    "action": "list_tasks",
                    "parameters": {"status_filter": "incomplete"},
                    "result": list_result if "list_result" in locals() else {}
                }]
            }
    
    elif any(word in message_lower for word in ["delete", "remove", "cancel"]):
        # For simplicity, assume the user wants to delete the first task
        # In real implementation, an AI agent would parse this more intelligently
        list_result = execute_mcp_tool(
            token=token,
            tool_name="list_tasks",
            arguments={"status_filter": "all"},
            db=db
        )
        
        if list_result.get("success") and list_result.get("tasks"):
            task_to_delete = list_result["tasks"][0]
            delete_result = execute_mcp_tool(
                token=token,
                tool_name="delete_task",
                arguments={"task_id": task_to_delete["id"]},
                db=db
            )
            
            return {
                "response": delete_result.get("message", "Task deleted"),
                "tool_calls": [list_result, delete_result],
                "agent_actions": [
                    {
                        "action": "list_tasks",
                        "parameters": {"status_filter": "all"},
                        "result": list_result
                    },
                    {
                        "action": "delete_task",
                        "parameters": {"task_id": task_to_delete["id"]},
                        "result": delete_result
                    }
                ]
            }
        else:
            return {
                "response": "No tasks found to delete.",
                "tool_calls": [list_result] if "list_result" in locals() else [],
                "agent_actions": [{
                    "action": "list_tasks",
                    "parameters": {"status_filter": "all"},
                    "result": list_result if "list_result" in locals() else {}
                }]
            }
    
    else:
        # Default response for unrecognized commands
        return {
            "response": f"I understand you said: '{message}'. I can help you manage tasks like adding, listing, completing, or deleting tasks. Try saying something like 'add buy groceries' or 'show my tasks'.",
            "tool_calls": [],
            "agent_actions": []
        }