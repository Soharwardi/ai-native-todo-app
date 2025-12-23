"""Event consumer for the AI-Native Todo Application"""

import json
import asyncio
from typing import Callable, Dict
from kafka import KafkaConsumer
from .models import BaseEvent, TaskEvent, UserEvent, ReminderEvent, AuditLogEvent


class EventConsumer:
    """Consumes events from Kafka/Redpanda"""
    
    def __init__(self, bootstrap_servers: str = "localhost:9092", group_id: str = "todo-app-group"):
        self.consumer = KafkaConsumer(
            bootstrap_servers=bootstrap_servers,
            group_id=group_id,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            key_deserializer=lambda k: k.decode('utf-8') if k else None,
            auto_offset_reset='earliest'
        )
        self.event_handlers: Dict[str, Callable] = {}
        
    def register_handler(self, topic: str, handler: Callable):
        """Register a handler for a specific topic"""
        self.event_handlers[topic] = handler
        
    def start_consuming(self):
        """Start consuming events"""
        # Subscribe to all relevant topics
        self.consumer.subscribe(['task-events', 'user-events', 'reminder-events', 'audit-log'])
        
        print("Starting event consumer...")
        try:
            for message in self.consumer:
                topic = message.topic
                event_data = message.value
                
                # Call the appropriate handler if registered
                if topic in self.event_handlers:
                    handler = self.event_handlers[topic]
                    try:
                        handler(event_data)
                    except Exception as e:
                        print(f"Error processing event for topic {topic}: {e}")
                else:
                    print(f"No handler registered for topic: {topic}")
                    
        except KeyboardInterrupt:
            print("Stopping event consumer...")
        finally:
            self.consumer.close()
    
    def stop_consuming(self):
        """Stop consuming events"""
        self.consumer.close()


import os


# Global event consumer instance
kafka_bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
event_consumer = EventConsumer(bootstrap_servers=kafka_bootstrap_servers)