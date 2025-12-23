"""Event models for the AI-Native Todo Application event-driven architecture"""

from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel


class BaseEvent(BaseModel):
    """Base event model with common fields"""
    event_id: str
    event_type: str
    timestamp: datetime
    source: str = "todo-app"
    version: str = "1.0"


class TaskEvent(BaseEvent):
    """Event model for task-related events"""
    user_id: int
    task_id: Optional[int] = None
    task_data: Optional[Dict[str, Any]] = None


class UserEvent(BaseEvent):
    """Event model for user-related events"""
    user_id: int
    user_data: Optional[Dict[str, Any]] = None


class ReminderEvent(BaseEvent):
    """Event model for reminder-related events"""
    user_id: int
    task_id: int
    reminder_time: datetime
    notification_sent: bool = False


class AuditLogEvent(BaseEvent):
    """Event model for audit logging"""
    user_id: Optional[int] = None
    action: str
    resource: str
    metadata: Dict[str, Any] = {}