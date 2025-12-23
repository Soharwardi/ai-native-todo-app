# Docker Configuration for AI-Native Todo Application

This directory contains the Docker configuration for the AI-Native Todo Application, preparing it for Kubernetes deployment.

## Overview

The application consists of three main services:
- **Frontend**: Next.js application running on port 3000
- **Backend**: FastAPI application running on port 8000
- **Database**: PostgreSQL database running on port 5432

## Docker Files

### Backend Dockerfile (`backend/Dockerfile`)
- Multi-stage build optimized for production
- Uses Python 3.13-slim as base image
- Includes system dependencies for PostgreSQL
- Exposes port 8000

### Frontend Dockerfile (`frontend/Dockerfile`)
- Multi-stage build with separate builder and runner stages
- Uses Node 18-alpine as base image
- Optimized for production with only necessary files
- Exposes port 3000

### Docker Compose (`docker-compose.yml`)
- Defines services for local development and testing
- Includes PostgreSQL database with health checks
- Sets up proper environment variables
- Configures service dependencies

## Running Locally

### Prerequisites
- Docker Desktop (with Docker Compose)
- At least 4GB of RAM recommended

### Start the Application
```bash
docker-compose up --build
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Backend API Docs: http://localhost:8000/docs
- Backend Redoc: http://localhost:8000/redoc

### Stop the Application
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f
```

## Environment Variables

### Backend Service
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT secret key
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time
- `DEBUG`: Debug mode (default: False)

### Frontend Service
- `NEXT_PUBLIC_API_URL`: Backend API URL

## Production Considerations

### Security
- Change default passwords in production
- Use secrets management for sensitive data
- Enable SSL/TLS for production deployments
- Implement proper firewall rules

### Performance
- Configure appropriate resource limits
- Set up monitoring and logging
- Implement caching strategies
- Use a reverse proxy (nginx) in production

### Database
- Use external PostgreSQL service in production
- Implement regular backups
- Set up read replicas for high availability
- Configure connection pooling

## Kubernetes Preparation

This Docker configuration serves as the foundation for Kubernetes deployment with:
- Proper service separation
- Health checks implemented
- Environment variable configuration
- Resource dependency management
- Production-ready image optimization

The next step is to create Helm charts for Kubernetes deployment, which will use these Docker images.