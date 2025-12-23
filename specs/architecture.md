# Todo Application - Architecture Specification

## System Architecture Overview

### Core Architecture Principles
- **Stateless Services**: All backend services must be stateless to enable horizontal scaling
- **Separation of State**: All state (data, session, etc.) lives in databases, Kafka, or Dapr state stores
- **API-First Design**: All functionality accessible through well-defined APIs
- **Event-Driven**: Asynchronous communication between services using message queues
- **AI-First**: Architecture designed to be consumed and controlled by AI agents

### Technology Stack Evolution

#### Phase I: Console Application
- Python 3.13+
- In-memory storage
- Console-based UI

#### Phase II: Full-Stack Web Application
- Frontend: Next.js (App Router)
- Backend: FastAPI
- Database: Neon PostgreSQL
- Authentication: Better Auth (JWT)
- ORM: SQLModel

#### Phase III: AI-Powered Chatbot
- Frontend: OpenAI ChatKit
- Backend: FastAPI
- AI: OpenAI Agents SDK
- MCP: Official MCP SDK
- Tools: Custom MCP tools for task management

#### Phase IV: Local Kubernetes
- Containerization: Docker
- Orchestration: Minikube
- Package Management: Helm Charts
- DevOps: kubectl-ai / kagent

#### Phase V: Cloud Production
- Message Queue: Kafka (Redpanda Cloud)
- Service Mesh: Dapr (Pub/Sub, State, Bindings, Secrets)
- Cloud: DigitalOcean Kubernetes (DOKS)
- Advanced Features: Recurring tasks, due dates, reminders, priorities, tags

## Data Architecture

### Phase I - In-Memory
- Simple Python data structures (lists, dictionaries)
- No persistence

### Phase II - SQL Database
- Neon PostgreSQL
- SQLModel ORM
- JWT-based authentication
- Multi-user support

### Phase V - Event-Driven
- Kafka for event streaming
- Dapr for state management
- Event sourcing patterns
- CQRS (Command Query Responsibility Segregation)

## API Architecture

### REST API Design
- All endpoints under `/api/` path
- JWT authentication required for all endpoints
- Users can only access their own data
- Standard HTTP status codes
- JSON responses

### MCP Tools Architecture (Phase III)
- AI agents interact with system through MCP tools
- MCP tools perform CRUD operations
- MCP tools are stateless
- Conversation history stored in database

## Security Architecture
- JWT-based authentication
- Role-based access control
- API rate limiting
- Input validation and sanitization
- Secure communication (HTTPS)

## Deployment Architecture
- Containerized applications
- Kubernetes orchestration
- Environment-specific configurations
- CI/CD pipeline integration
- Monitoring and logging