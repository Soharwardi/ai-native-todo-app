# Helm Charts for AI-Native Todo Application

This directory contains the Helm charts for deploying the AI-Native Todo Application on Kubernetes.

## Overview

The Helm chart deploys the complete AI-Native Todo Application with:
- **Frontend**: Next.js application
- **Backend**: FastAPI application with AI capabilities
- **Database**: PostgreSQL for data persistence
- **MCP Server**: For AI tool integration

## Chart Structure

```
todo-app/
├── Chart.yaml          # Chart metadata
├── values.yaml         # Default configuration values
├── templates/          # Kubernetes resource templates
│   ├── _helpers.tpl    # Template helper functions
│   ├── backend-deployment.yaml
│   ├── backend-service.yaml
│   ├── frontend-deployment.yaml
│   ├── frontend-service.yaml
│   ├── ingress.yaml    # Optional ingress configuration
│   └── NOTES.txt       # Post-installation notes
└── README.md           # This file
```

## Prerequisites

- Kubernetes 1.19+
- Helm 3.0+
- PV provisioner support in the underlying infrastructure

## Installing the Chart

To install the chart with the release name `todo-release`:

```bash
helm install todo-release ./todo-app
```

To install with custom values:

```bash
helm install todo-release ./todo-app --values my-values.yaml
```

## Configuration

The following table lists the configurable parameters of the todo-app chart and their default values.

### Frontend Parameters

| Parameter                          | Description                                      | Default                          |
|------------------------------------|--------------------------------------------------|----------------------------------|
| `frontend.replicaCount`            | Number of frontend replicas                      | `1`                              |
| `frontend.image.repository`        | Frontend image repository                        | `todo-frontend`                  |
| `frontend.image.pullPolicy`        | Frontend image pull policy                       | `IfNotPresent`                   |
| `frontend.image.tag`               | Frontend image tag                               | `""`                             |
| `frontend.service.type`            | Frontend service type                            | `ClusterIP`                      |
| `frontend.service.port`            | Frontend service port                            | `3000`                           |
| `frontend.ingress.enabled`         | Enable ingress resource for frontend             | `false`                          |

### Backend Parameters

| Parameter                          | Description                                      | Default                          |
|------------------------------------|--------------------------------------------------|----------------------------------|
| `backend.replicaCount`             | Number of backend replicas                       | `1`                              |
| `backend.image.repository`         | Backend image repository                         | `todo-backend`                   |
| `backend.image.pullPolicy`         | Backend image pull policy                        | `IfNotPresent`                   |
| `backend.image.tag`                | Backend image tag                                | `""`                             |
| `backend.service.type`             | Backend service type                             | `ClusterIP`                      |
| `backend.service.port`             | Backend service port                             | `8000`                           |

### Database Parameters

| Parameter                          | Description                                      | Default                          |
|------------------------------------|--------------------------------------------------|----------------------------------|
| `database.enabled`                 | Enable PostgreSQL database                       | `true`                           |
| `database.postgresql.auth.postgresPassword` | PostgreSQL password                       | `"password"`                     |
| `database.postgresql.auth.database` | PostgreSQL database name                         | `"todo_app"`                     |

## Customizing Values

Create a `my-values.yaml` file to override default values:

```yaml
frontend:
  replicaCount: 2
  service:
    type: LoadBalancer
    port: 80

backend:
  replicaCount: 2
  service:
    port: 8000

config:
  backend:
    secretKey: "your-production-secret-key"
    debug: "False"
```

## Upgrading the Chart

To upgrade the chart:

```bash
helm upgrade todo-release ./todo-app --values my-values.yaml
```

## Uninstalling the Chart

To uninstall/delete the `todo-release` deployment:

```bash
helm uninstall todo-release
```

This command removes all the Kubernetes components associated with the chart and deletes the release.

## Running on Minikube

For local development with Minikube:

1. Start Minikube:
```bash
minikube start
```

2. Install the chart:
```bash
helm install todo-release ./todo-app
```

3. Access the application:
```bash
minikube service todo-release-todo-app-frontend --url
```

## Production Considerations

### Security
- Use strong passwords for database authentication
- Enable TLS for ingress
- Use secrets for sensitive configuration
- Configure proper RBAC permissions

### Performance
- Set appropriate resource limits and requests
- Configure horizontal pod autoscaling
- Use persistent volumes for database storage
- Implement proper monitoring and logging

### Database
- Use external PostgreSQL service for production
- Implement regular backups
- Set up read replicas for high availability
- Configure connection pooling

## Architecture

The application follows a microservices architecture with:
- Frontend service handling user interface
- Backend service managing API and business logic
- Database service for data persistence
- MCP server for AI tool integration
- Proper service discovery and communication