"""Task event handler for the AI-Native Todo Application"""

from sqlmodel import Session
from ...models.task import Task
from ...models.user import User
from ...database.database import get_session
from ..models import TaskEvent
from datetime import datetime


class TaskEventHandler:
    """Handles task-related events"""
    
    def __init__(self, db_session: Session):
        self.db_session = db_session
    
    def process_event(self, event: TaskEvent):
        """Process a task event"""
        print(f"Processing task event: {event.event_type} for task {event.task_id}")
        
        if event.event_type == "TASK_CREATED":
            self._handle_task_created(event)
        elif event.event_type == "TASK_UPDATED":
            self._handle_task_updated(event)
        elif event.event_type == "TASK_COMPLETED":
            self._handle_task_completed(event)
        elif event.event_type == "TASK_DELETED":
            self._handle_task_deleted(event)
        else:
            print(f"Unknown task event type: {event.event_type}")
    
    def _handle_task_created(self, event: TaskEvent):
        """Handle task created event"""
        print(f"Task created: {event.task_id} - {event.task_data.get('description', 'No description')}")
        
        # In a real implementation, we might trigger notifications or other business logic
        # For example, send notification to user about new task creation
        pass
    
    def _handle_task_updated(self, event: TaskEvent):
        """Handle task updated event"""
        print(f"Task updated: {event.task_id} - {event.task_data.get('description', 'No description')}")
        
        # In a real implementation, we might trigger notifications about task updates
        pass
    
    def _handle_task_completed(self, event: TaskEvent):
        """Handle task completed event"""
        print(f"Task completed: {event.task_id}")
        
        # In a real implementation, we might trigger:
        # - Completion notifications
        # - Achievement tracking
        # - Related task activation
        pass
    
    def _handle_task_deleted(self, event: TaskEvent):
        """Handle task deleted event"""
        print(f"Task deleted: {event.task_id}")
        
        # In a real implementation, we might trigger:
        # - Cleanup of related resources
        # - Notifications about deletion
        pass


def process_task_event_handler(event_data: dict):
    """Process task event handler function for the consumer"""
    from ...database.database import get_session
    
    # In a real implementation, we would get a session from the dependency injection system
    # For this example, we'll create a session directly
    for session in get_session():
        handler = TaskEventHandler(session)
        event = TaskEvent(**event_data)
        handler.process_event(event)
        break  # get_session() is a generator, so we only process once