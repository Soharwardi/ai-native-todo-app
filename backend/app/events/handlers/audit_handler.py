"""Audit log event handler for the AI-Native Todo Application"""

from datetime import datetime
from sqlmodel import Session
from ..models import AuditLogEvent


class AuditLogEventHandler:
    """Handles audit log events"""
    
    def __init__(self, db_session: Session):
        self.db_session = db_session
    
    def process_event(self, event: AuditLogEvent):
        """Process an audit log event"""
        print(f"Audit log: User {event.user_id} performed {event.action} on {event.resource}")
        print(f"Metadata: {event.metadata}")
        
        # In a real implementation, we would store this in an audit log database
        # or send it to a logging service
        self._store_audit_log(event)
    
    def _store_audit_log(self, event: AuditLogEvent):
        """Store audit log entry"""
        # In a real implementation, we would create an audit log entry in the database
        # For now, we just print it
        print(f"Audit entry stored: {event.event_type} - {event.action} on {event.resource}")


def process_audit_log_event_handler(event_data: dict):
    """Process audit log event handler function for the consumer"""
    from ...database.database import get_session
    
    # In a real implementation, we would get a session from the dependency injection system
    # For this example, we'll create a session directly
    for session in get_session():
        handler = AuditLogEventHandler(session)
        event = AuditLogEvent(**event_data)
        handler.process_event(event)
        break  # get_session() is a generator, so we only process once