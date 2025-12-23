"""MCP Server Implementation"""

import asyncio
import json
from typing import Dict, Any, Optional, Callable
from sqlmodel import Session
from fastapi import Depends, HTTPException, status
from ...app.database.database import get_session
from ...app.core.security import decode_access_token
from ..tools.task_tools import TaskTools


class MCPServer:
    """Main MCP Server that handles tool execution."""
    
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
        self._initialize_tools()
    
    def _initialize_tools(self):
        """Initialize all available MCP tools."""
        # These will be set dynamically based on user context
        pass
    
    def execute_tool(self, token: str, tool_name: str, arguments: Dict[str, Any], db: Session) -> Dict[str, Any]:
        """Execute an MCP tool with authentication."""
        # Decode and validate the token
        payload = decode_access_token(token)
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
            )
        
        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
            )
        
        # Initialize tools with user context
        task_tools = TaskTools(db, user_id)
        
        # Execute the appropriate tool
        if tool_name == "add_task":
            description = arguments.get("description", "")
            completed = arguments.get("completed", False)
            return task_tools.add_task(description, completed)
        
        elif tool_name == "list_tasks":
            status_filter = arguments.get("status_filter", "all")
            limit = arguments.get("limit", 50)
            offset = arguments.get("offset", 0)
            return task_tools.list_tasks(status_filter, limit, offset)
        
        elif tool_name == "update_task":
            task_id = arguments.get("task_id")
            description = arguments.get("description", "")
            if task_id is None:
                return {
                    "success": False,
                    "error": "task_id is required",
                    "message": "Failed to update task: task_id is required"
                }
            return task_tools.update_task(task_id, description)
        
        elif tool_name == "complete_task":
            task_id = arguments.get("task_id")
            completed = arguments.get("completed", True)
            if task_id is None:
                return {
                    "success": False,
                    "error": "task_id is required",
                    "message": "Failed to complete task: task_id is required"
                }
            return task_tools.complete_task(task_id, completed)
        
        elif tool_name == "delete_task":
            task_id = arguments.get("task_id")
            if task_id is None:
                return {
                    "success": False,
                    "error": "task_id is required",
                    "message": "Failed to delete task: task_id is required"
                }
            return task_tools.delete_task(task_id)
        
        else:
            return {
                "success": False,
                "error": f"Unknown tool: {tool_name}",
                "message": f"Unknown tool: {tool_name}"
            }


# Global instance of the MCP server
mcp_server = MCPServer()


def execute_mcp_tool(token: str, tool_name: str, arguments: Dict[str, Any], db: Session) -> Dict[str, Any]:
    """Execute an MCP tool with the given parameters."""
    return mcp_server.execute_tool(token, tool_name, arguments, db)