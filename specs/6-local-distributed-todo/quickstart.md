# Quickstart: Local Distributed Todo System (Minikube)

## Prerequisites

- **Docker Desktop** (or equivalent)
- **Minikube** (installed & running: `minikube start`)
- **Helm** (v3+)
- **Kubectl** (configured to point to Minikube)
- **Dapr CLI** (optional, for local dev outside K8s)

## Setup Instructions

### 1. Initialize Cluster

```bash
minikube start --cpus=4 --memory=8192 --disk-size=20g
minikube addons enable ingress
```

### 2. Install Infrastructure (Kafka, Postgres, Dapr)

```bash
# Add Helm Repos
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo add dapr https://dapr.github.io/helm-charts
helm repo add strimzi https://strimzi.io/charts/
helm repo update

# Install Dapr
helm upgrade --install dapr dapr/dapr \
  --version=1.14.0 \
  --namespace dapr-system \
  --create-namespace \
  --wait

# Install Strimzi (Kafka Operator)
helm upgrade --install strimzi-kafka strimzi/strimzi-kafka-operator \
  --namespace kafka \
  --create-namespace \
  --wait

# Apply Kafka Cluster CRD (Wait for Operator first)
kubectl apply -f k8s/kafka-cluster.yaml -n kafka

# Install PostgreSQL (Neon Replacement)
helm upgrade --install neon-db bitnami/postgresql \
  --set auth.username=todo_user \
  --set auth.password=todo_password \
  --set auth.database=todo_db \
  --namespace todo-app \
  --create-namespace \
  --wait
```

### 3. Deploy Application Services

```bash
# Build Docker Images (Point to Minikube Docker Daemon)
eval $(minikube docker-env)
docker build -t todo-backend:latest ./backend
docker build -t todo-frontend:latest ./frontend

# Deploy Helm Chart
helm upgrade --install todo-app ./k8s/helm/todo-app \
  --namespace todo-app \
  --create-namespace \
  --wait
```

### 4. Verify Deployment

```bash
# Check Pods
kubectl get pods -n todo-app

# Port Forward Frontend
kubectl port-forward svc/todo-frontend 3000:3000 -n todo-app
# Access at http://localhost:3000

# Port Forward API (for testing)
kubectl port-forward svc/todo-backend 8000:8000 -n todo-app
# Access Swagger at http://localhost:8000/docs
```

## Troubleshooting

- **CrashLoopBackOff**: Check logs `kubectl logs -f <pod> -n todo-app`.
- **Dapr Sidecar Issues**: Check `daprd` logs in sidecar container.
- **Kafka Connection**: Ensure Kafka bootstrap service is reachable (`my-cluster-kafka-bootstrap.kafka.svc.cluster.local:9092`).
