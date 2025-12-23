# Phase V - Advanced Cloud Deployment

This phase implements the advanced cloud deployment features of the AI-Native Todo Application with an event-driven architecture.

## Overview

Phase V introduces:
- **Kafka/Redpanda** for event streaming
- **Dapr** for distributed application runtime
- **Event-driven architecture** with producers and consumers
- **Advanced cloud deployment** on Kubernetes with event streaming capabilities

## Components

### Event Models
- `BaseEvent`: Base class for all events
- `TaskEvent`: Represents task-related events (created, updated, completed, deleted)
- `UserEvent`: Represents user-related events
- `ReminderEvent`: Represents reminder-related events
- `AuditLogEvent`: Represents audit log events

### Event Publishers
- `EventPublisher`: Publishes events to Kafka/Redpanda topics
- Integrated with all task operations in the API layer

### Event Consumers
- `EventConsumer`: Consumes events from Kafka/Redpanda topics
- `TaskEventHandler`: Handles task-related events
- `ReminderEventHandler`: Handles reminder-related events
- `AuditLogEventHandler`: Handles audit log events

### Event Topics
- `task-events`: Task lifecycle events
- `user-events`: User lifecycle events
- `reminder-events`: Reminder scheduling events
- `audit-log`: Audit logging events

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │    │    Backend       │    │   Event         │
│   (Next.js)     │───▶│    (FastAPI)     │───▶│   Streaming     │
│                 │    │                  │    │   (Redpanda)    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌──────────────────┐
                       │   Event          │
                       │   Consumers      │
                       │   (Handlers)     │
                       └──────────────────┘
```

## Event Flow

1. User performs an action (create/update/delete task)
2. Backend API processes the request
3. Event is published to appropriate Kafka topic
4. Event consumer receives and processes the event
5. Business logic is executed based on the event type

## Configuration

### Environment Variables
- `KAFKA_BOOTSTRAP_SERVERS`: Kafka/Redpanda bootstrap servers (default: localhost:9092)

### Docker Compose Services
- `redpanda`: Kafka replacement for event streaming
- `redpanda-console`: Monitoring console for Redpanda
- `dapr_placement`: Dapr placement service
- `backend`: FastAPI application with event publisher
- `frontend`: Next.js frontend application

## Running the Application

To run the full event-driven application:

```bash
docker-compose up -d
```

The application will start with:
- PostgreSQL database
- Redpanda (Kafka) for event streaming
- Redpanda console for monitoring
- Dapr placement service
- Backend API with event publishing
- Frontend application

Access the application at `http://localhost:3000` and the Redpanda console at `http://localhost:8080`.