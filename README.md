# AI-Native Todo Application 
 
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) 
[![Python 3.13+](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org/downloads/) 
 
> A spec-driven, AI-Native Todo Application that evolves from a simple console app into a cloud-native, AI-powered, event-driven system deployed on Kubernetes. 
 
## ^^ Project Overview 
 
This project serves as a comprehensive training ground for AI-Native System Architecture, demonstrating how specifications can drive the complete development lifecycle from simple console applications to complex, AI-powered, cloud-native systems. 
 
### ^^ Core Philosophy 
- *** Spec-Driven Development***: Every feature defined in Markdown specifications before implementation 
- *** AI-First Design***: All system components designed for AI consumption and control 
- *** Cloud-Native Architecture***: Stateless, scalable, and containerized from the beginning 
- *** Event-Driven Patterns***: Asynchronous, resilient, and scalable system design 
- *** Reusability***: All AI logic, tools, and behaviors designed for reuse 
 
## ^^ Architecture Evolution 
 
^^ Phase I: Python Console Application 
- * Technology*: Python 3.13+ with in-memory storage 
- * Features*: Add, view, update, delete, mark tasks complete 
 
^^ Phase II: Full-Stack Web Application 
- * Frontend*: Next.js (App Router) with TypeScript 
- * Backend*: FastAPI with SQLModel 
- * Database*: PostgreSQL (Neon) 
- * Authentication*: JWT with Better Auth 
 
^^ Phase III: AI-Powered Todo Chatbot 
- * Frontend*: OpenAI ChatKit 
- * Backend*: FastAPI with OpenAI Agents SDK 
- * MCP*: Model Context Protocol tools for AI interaction 
 
^^ Phase IV: Kubernetes Deployment 
- * Containerization*: Docker 
- * Orchestration*: Kubernetes with Minikube 
- * Packaging*: Helm Charts 
 
^^ Phase V: Advanced Cloud Deployment 
- * Event Streaming*: Kafka/Redpanda 
- * Distributed Runtime*: Dapr 
- * Event-Driven Architecture*: Publishers and consumers 
 
## ^^ Tech Stack 
 
^^ Getting Started 
 
### Prerequisites 
- Docker Desktop (with WSL 2 on Windows) 
- Git 
- Node.js 18+ (optional, for frontend development) 
 
### Quick Start with Docker 
 
```bash 
# Start all services with Docker Compose 
docker-compose up -d 
``` 
 
### Console App 
```bash 
python todo_app.py 
``` 
 
## ^^ Features 
 
- ** Core Task Management** 
  - Add, view, update, delete tasks 
  - Mark tasks as complete/incomplete 
  - Multi-user support with authentication 
  - Responsive web interface 
- ** AI-Powered Features** 
  - Natural language task management 
  - MCP tools for AI interaction 
  - Chatbot interface for task control 
- ** Advanced Features** 
  - Event-driven architecture 
  - Real-time notifications 
  - Audit logging 
  - Reminder scheduling 
  - Kubernetes deployment 
 
## ^^ Repository Structure 
``` 
/specs/                    # All project specifications 
^^ overview.md            # Project overview 
^^ architecture.md        # Architecture specification 
^^ features/              # Feature specifications 
^^ api/                   # API specifications 
^^ database/              # Database schema specifications 
^^ ui/                    # UI specifications 
/backend/                 # FastAPI backend 
^^ app/                   # Application code 
^^ main.py               # Main application entry point 
^^ requirements.txt       # Python dependencies 
/frontend/                # Next.js frontend 
^^ app/                   # App Router pages 
^^ components/           # Reusable components 
^^ package.json          # Node.js dependencies 
/helm/                    # Helm charts for Kubernetes 
/docker/                  # Docker configuration 
``` 
 
## ^^ License 
 
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details. 
