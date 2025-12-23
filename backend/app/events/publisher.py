"""Event publisher for the AI-Native Todo Application"""

import json
import uuid
from datetime import datetime
from typing import Any, Dict
from fastapi import Depends
from kafka import KafkaProducer
from .models import BaseEvent, TaskEvent, UserEvent, ReminderEvent, AuditLogEvent


class EventPublisher:
    """Publishes events to Kafka/Redpanda"""
    
    def __init__(self, bootstrap_servers: str = "localhost:9092"):
        self.producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            key_serializer=lambda k: k.encode('utf-8') if k else None
        )
    
    def publish_event(self, event: BaseEvent, topic: str):
        """Publish an event to a specific topic"""
        event_dict = event.dict()
        key = str(event.event_id)
        
        future = self.producer.send(topic, key=key, value=event_dict)
        # Wait for the message to be sent
        record_metadata = future.get(timeout=10)
        return record_metadata
    
    def publish_task_event(self, event_type: str, user_id: int, task_id: int = None, task_data: Dict[str, Any] = None):
        """Publish a task-related event"""
        event = TaskEvent(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            timestamp=datetime.utcnow(),
            user_id=user_id,
            task_id=task_id,
            task_data=task_data
        )
        return self.publish_event(event, "task-events")
    
    def publish_user_event(self, event_type: str, user_id: int, user_data: Dict[str, Any] = None):
        """Publish a user-related event"""
        event = UserEvent(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            timestamp=datetime.utcnow(),
            user_id=user_id,
            user_data=user_data
        )
        return self.publish_event(event, "user-events")
    
    def publish_reminder_event(self, user_id: int, task_id: int, reminder_time: datetime):
        """Publish a reminder-related event"""
        event = ReminderEvent(
            event_id=str(uuid.uuid4()),
            event_type="REMINDER_CREATED",
            timestamp=datetime.utcnow(),
            user_id=user_id,
            task_id=task_id,
            reminder_time=reminder_time
        )
        return self.publish_event(event, "reminder-events")
    
    def publish_audit_log(self, action: str, resource: str, user_id: int = None, metadata: Dict[str, Any] = None):
        """Publish an audit log event"""
        event = AuditLogEvent(
            event_id=str(uuid.uuid4()),
            event_type="AUDIT_LOG",
            timestamp=datetime.utcnow(),
            user_id=user_id,
            action=action,
            resource=resource,
            metadata=metadata or {}
        )
        return self.publish_event(event, "audit-log")
    
    def close(self):
        """Close the producer connection"""
        if self.producer:
            self.producer.close()


import os


# Global event publisher instance
kafka_bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
event_publisher = EventPublisher(bootstrap_servers=kafka_bootstrap_servers)