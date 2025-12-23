"""MCP Tools for Task Management"""

from typing import Dict, Any, Optional
from sqlmodel import Session, select
from ...app.models.task import Task, TaskCreate, TaskUpdate
from ...app.models.user import User
from ...app.core.security import decode_access_token
from ...app.database.database import get_session


class TaskTools:
    """Implementation of MCP tools for task management."""
    
    def __init__(self, db_session: Session, user_id: int):
        self.db_session = db_session
        self.user_id = user_id
    
    def add_task(self, description: str, completed: bool = False) -> Dict[str, Any]:
        """Add a new task via MCP tool."""
        try:
            # Validate input
            if not description or not description.strip():
                return {
                    "success": False,
                    "error": "Task description cannot be empty",
                    "message": "Failed to add task: Task description cannot be empty"
                }
            
            # Create task
            task_create = TaskCreate(description=description.strip(), completed=completed)
            db_task = Task.model_validate(task_create)
            db_task.user_id = self.user_id
            
            self.db_session.add(db_task)
            self.db_session.commit()
            self.db_session.refresh(db_task)
            
            return {
                "success": True,
                "task": self._task_to_dict(db_task),
                "message": f"Task '{db_task.description}' added successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to add task: {str(e)}"
            }
    
    def list_tasks(self, status_filter: str = "all", limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        """List tasks via MCP tool."""
        try:
            # Build query
            query = select(Task).where(Task.user_id == self.user_id)
            
            if status_filter == "completed":
                query = query.where(Task.completed == True)
            elif status_filter == "incomplete":
                query = query.where(Task.completed == False)
            elif status_filter != "all":
                return {
                    "success": False,
                    "error": "Invalid status filter value",
                    "message": "Failed to list tasks: Invalid status filter value"
                }
            
            # Apply pagination
            query = query.offset(offset).limit(limit).order_by(Task.created_at.desc())
            
            tasks = self.db_session.exec(query).all()
            
            return {
                "success": True,
                "tasks": [self._task_to_dict(task) for task in tasks],
                "total": len(tasks),
                "message": f"Retrieved {len(tasks)} {status_filter} tasks"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to list tasks: {str(e)}"
            }
    
    def update_task(self, task_id: int, description: str) -> Dict[str, Any]:
        """Update a task via MCP tool."""
        try:
            # Validate input
            if not description or not description.strip():
                return {
                    "success": False,
                    "error": "Task description cannot be empty",
                    "message": "Failed to update task: Task description cannot be empty"
                }
            
            # Find task
            db_task = self.db_session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == self.user_id)
            ).first()
            
            if not db_task:
                return {
                    "success": False,
                    "error": "Task not found",
                    "message": f"Failed to update task: Task with ID {task_id} not found"
                }
            
            # Update task
            db_task.description = description.strip()
            self.db_session.add(db_task)
            self.db_session.commit()
            self.db_session.refresh(db_task)
            
            return {
                "success": True,
                "task": self._task_to_dict(db_task),
                "message": f"Task {task_id} updated successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to update task: {str(e)}"
            }
    
    def complete_task(self, task_id: int, completed: bool) -> Dict[str, Any]:
        """Complete/incomplete a task via MCP tool."""
        try:
            # Find task
            db_task = self.db_session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == self.user_id)
            ).first()
            
            if not db_task:
                return {
                    "success": False,
                    "error": "Task not found",
                    "message": f"Failed to complete task: Task with ID {task_id} not found"
                }
            
            # Update completion status
            db_task.completed = completed
            self.db_session.add(db_task)
            self.db_session.commit()
            self.db_session.refresh(db_task)
            
            status_text = "complete" if completed else "incomplete"
            return {
                "success": True,
                "task": self._task_to_dict(db_task),
                "message": f"Task {task_id} marked as {status_text}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to complete task: {str(e)}"
            }
    
    def delete_task(self, task_id: int) -> Dict[str, Any]:
        """Delete a task via MCP tool."""
        try:
            # Find task
            db_task = self.db_session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == self.user_id)
            ).first()
            
            if not db_task:
                return {
                    "success": False,
                    "error": "Task not found",
                    "message": f"Failed to delete task: Task with ID {task_id} not found"
                }
            
            # Delete task
            self.db_session.delete(db_task)
            self.db_session.commit()
            
            return {
                "success": True,
                "message": f"Task {task_id} deleted successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to delete task: {str(e)}"
            }
    
    def _task_to_dict(self, task: Task) -> Dict[str, Any]:
        """Convert a Task object to a dictionary."""
        return {
            "id": task.id,
            "description": task.description,
            "completed": task.completed,
            "created_at": task.created_at.isoformat() if task.created_at else None,
            "updated_at": task.updated_at.isoformat() if task.updated_at else None,
            "user_id": task.user_id
        }