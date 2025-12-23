# PowerShell Deployment script for AI-Native Todo Application on Minikube

Write-Host "🚀 Starting deployment of AI-Native Todo Application on Minikube..." -ForegroundColor Green

# Check if minikube is installed
if (!(Get-Command minikube -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Minikube is not installed. Please install minikube first." -ForegroundColor Red
    Write-Host "Installation guide: https://minikube.sigs.k8s.io/docs/start/" -ForegroundColor Yellow
    exit 1
}

# Check if helm is installed
if (!(Get-Command helm -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Helm is not installed. Please install helm first." -ForegroundColor Red
    Write-Host "Installation guide: https://helm.sh/docs/intro/install/" -ForegroundColor Yellow
    exit 1
}

# Start minikube if not already running
$minikubeStatus = minikube status --format='{{.Host}}' 2>$null
if ($minikubeStatus -ne "Running") {
    Write-Host "🌟 Starting Minikube..." -ForegroundColor Yellow
    minikube start --cpus=2 --memory=4gb --disk-size=20gb
} else {
    Write-Host "✅ Minikube is already running" -ForegroundColor Green
}

# Enable ingress addon
Write-Host "⚙️  Enabling Minikube addons..." -ForegroundColor Yellow
minikube addons enable ingress
minikube addons enable metrics-server

# Wait for ingress controller to be ready
Write-Host "⏳ Waiting for ingress controller to be ready..." -ForegroundColor Yellow
kubectl wait --namespace ingress-nginx --for=condition=ready pod --selector=app.kubernetes.io/component=controller --timeout=180s

# Set Docker environment to use Minikube's Docker daemon
Write-Host "🐳 Setting Docker environment to Minikube..." -ForegroundColor Yellow
minikube docker-env | Invoke-Expression

# Build Docker images
Write-Host "🐳 Building Docker images..." -ForegroundColor Yellow

# Build backend image
Write-Host "🏗️  Building backend image..." -ForegroundColor Yellow
Set-Location backend
docker build -t todo-backend:latest .
Set-Location ..

# Build frontend image
Write-Host "🏗️  Building frontend image..." -ForegroundColor Yellow
Set-Location frontend
docker build -t todo-frontend:latest .
Set-Location ..

# Deploy using Helm
Write-Host "🚢 Deploying application with Helm..." -ForegroundColor Yellow
helm upgrade --install todo-app ./helm/todo-app `
  --set frontend.image.repository=todo-frontend `
  --set frontend.image.tag=latest `
  --set backend.image.repository=todo-backend `
  --set backend.image.tag=latest `
  --set database.postgresql.auth.postgresPassword=secretpassword `
  --set config.backend.secretKey=supersecretkeyforminikubedeployment

# Wait for deployments to be ready
Write-Host "⏳ Waiting for deployments to be ready..." -ForegroundColor Yellow
kubectl wait --for=condition=ready pod -l app=frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app=backend --timeout=300s

# Get service URLs
Write-Host "🌐 Application is now deployed!" -ForegroundColor Green
Write-Host ""
Write-Host "Frontend URL: $(minikube service todo-app-frontend --url)" -ForegroundColor Cyan
Write-Host "Backend URL: $(minikube service todo-app-backend --url)" -ForegroundColor Cyan
Write-Host ""
Write-Host "You can also access the application using the Minikube ingress:" -ForegroundColor White
Write-Host "http://todo.local (add this to your /etc/hosts file if using ingress)" -ForegroundColor White
Write-Host ""
Write-Host "To view application status:" -ForegroundColor White
Write-Host "  kubectl get pods" -ForegroundColor White
Write-Host "  kubectl get services" -ForegroundColor White
Write-Host "  kubectl get deployments" -ForegroundColor White
Write-Host ""
Write-Host "To view logs:" -ForegroundColor White
Write-Host "  kubectl logs deployment/todo-app-frontend" -ForegroundColor White
Write-Host "  kubectl logs deployment/todo-app-backend" -ForegroundColor White
Write-Host ""
Write-Host "To access the Kubernetes dashboard:" -ForegroundColor White
Write-Host "  minikube dashboard" -ForegroundColor White
Write-Host ""
Write-Host "✅ Deployment completed successfully!" -ForegroundColor Green