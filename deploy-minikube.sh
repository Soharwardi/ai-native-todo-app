#!/bin/bash

# Deployment script for AI-Native Todo Application on Minikube

set -e  # Exit on any error

echo "🚀 Starting deployment of AI-Native Todo Application on Minikube..."

# Check if minikube is installed
if ! command -v minikube &> /dev/null; then
    echo "❌ Minikube is not installed. Please install minikube first."
    echo "Installation guide: https://minikube.sigs.k8s.io/docs/start/"
    exit 1
fi

# Check if helm is installed
if ! command -v helm &> /dev/null; then
    echo "❌ Helm is not installed. Please install helm first."
    echo "Installation guide: https://helm.sh/docs/intro/install/"
    exit 1
fi

# Start minikube if not already running
if ! minikube status &> /dev/null; then
    echo "🌟 Starting Minikube..."
    minikube start --cpus=2 --memory=4g --disk-size=20g
else
    echo "✅ Minikube is already running"
fi

# Enable ingress addon
echo "⚙️  Enabling Minikube addons..."
minikube addons enable ingress
minikube addons enable metrics-server

# Wait for ingress controller to be ready
echo "⏳ Waiting for ingress controller to be ready..."
kubectl wait --namespace ingress-nginx \
  --for=condition=ready pod \
  --selector=app.kubernetes.io/component=controller \
  --timeout=180s

# Build Docker images
echo "🐳 Building Docker images..."
eval $(minikube docker-env)

# Build backend image
echo "🏗️  Building backend image..."
cd backend
docker build -t todo-backend:latest .
cd ..

# Build frontend image
echo "🏗️  Building frontend image..."
cd frontend
docker build -t todo-frontend:latest .
cd ..

# Return to project root
cd ..

# Deploy using Helm
echo "🚢 Deploying application with Helm..."
helm upgrade --install todo-app ./helm/todo-app \
  --set frontend.image.repository=todo-frontend \
  --set frontend.image.tag=latest \
  --set backend.image.repository=todo-backend \
  --set backend.image.tag=latest \
  --set database.postgresql.auth.postgresPassword=secretpassword \
  --set config.backend.secretKey=supersecretkeyforminikubedeployment

# Wait for deployments to be ready
echo "⏳ Waiting for deployments to be ready..."
kubectl wait --for=condition=ready pod -l app=frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app=backend --timeout=300s

# Get service URLs
echo "🌐 Application is now deployed!"
echo ""
echo "Frontend URL: $(minikube service todo-app-frontend --url)"
echo "Backend URL: $(minikube service todo-app-backend --url)"
echo ""
echo "You can also access the application using the Minikube ingress:"
echo "http://todo.local (add this to your /etc/hosts file if using ingress)"
echo ""
echo "To view application status:"
echo "  kubectl get pods"
echo "  kubectl get services"
echo "  kubectl get deployments"
echo ""
echo "To view logs:"
echo "  kubectl logs deployment/todo-app-frontend"
echo "  kubectl logs deployment/todo-app-backend"
echo ""
echo "To access the Kubernetes dashboard:"
echo "  minikube dashboard"
echo ""
echo "✅ Deployment completed successfully!"