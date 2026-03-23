# Deployment Guide 🚀

Complete guide for deploying the Hello World Application in various environments.

## Table of Contents

- [Local Deployment](#local-deployment)
- [Container Deployment](#container-deployment)
- [Production Considerations](#production-considerations)
- [Scaling](#scaling)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

## Local Deployment

### Quick Start

```bash
# Setup and run
./scripts/setup.sh
./scripts/run.sh
```

Access at: `http://localhost:8501`

### Manual Deployment

```bash
# Activate virtual environment
source .venv/bin/activate

# Set environment variables
export APP_PORT=8501
export APP_HOST=0.0.0.0
export LOG_LEVEL=INFO

# Run application
streamlit run src/app.py --server.port=$APP_PORT --server.address=$APP_HOST
```

### Custom Port

```bash
# Using environment variable
APP_PORT=8080 ./scripts/run.sh

# Or edit .env file
echo "APP_PORT=8080" >> .env
./scripts/run.sh
```

## Container Deployment

### Build Container

```bash
# Build with version tag
./scripts/build.sh v1.0.0

# Or manually
docker build -t hello-world-app:v1.0.0 .
```

### Deploy Container

```bash
# Deploy with script
./scripts/deploy.sh v1.0.0 8501

# Or manually
docker run -d \
  --name hello-world-app \
  -p 8501:8501 \
  --env-file .env \
  --restart unless-stopped \
  hello-world-app:v1.0.0
```

### Container Management

```bash
# View logs
docker logs hello-world-app
docker logs -f hello-world-app  # Follow

# Check status
docker ps --filter "name=hello-world-app"

# Check health
docker inspect --format='{{.State.Health.Status}}' hello-world-app

# Stop container
docker stop hello-world-app

# Restart container
docker restart hello-world-app

# Remove container
docker rm -f hello-world-app
```

### Environment Variables

Create `.env` file:

```bash
APP_PORT=8501
APP_HOST=0.0.0.0
APP_TITLE=Hello World Application
LOG_LEVEL=INFO
ENVIRONMENT=production
```

Pass to container:

```bash
docker run -d \
  --name hello-world-app \
  -p 8501:8501 \
  --env-file .env \
  hello-world-app:latest
```

## Docker Compose

### docker-compose.yml

```yaml
version: '3.8'

services:
  hello-world-app:
    image: hello-world-app:latest
    container_name: hello-world-app
    ports:
      - "8501:8501"
    env_file:
      - .env
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 5s
    networks:
      - app-network

networks:
  app-network:
    driver: bridge
```

### Deploy with Docker Compose

```bash
# Start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Rebuild and restart
docker-compose up -d --build
```

## Cloud Deployment

### AWS ECS

**Task Definition** (`task-definition.json`):

```json
{
  "family": "hello-world-app",
  "containerDefinitions": [
    {
      "name": "hello-world-app",
      "image": "your-registry/hello-world-app:latest",
      "portMappings": [
        {
          "containerPort": 8501,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {"name": "APP_PORT", "value": "8501"},
        {"name": "APP_HOST", "value": "0.0.0.0"},
        {"name": "ENVIRONMENT", "value": "production"}
      ],
      "healthCheck": {
        "command": ["CMD-SHELL", "curl -f http://localhost:8501/_stcore/health || exit 1"],
        "interval": 30,
        "timeout": 5,
        "retries": 3
      }
    }
  ],
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512"
}
```

### Kubernetes

**Deployment** (`k8s/deployment.yaml`):

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hello-world-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: hello-world-app
  template:
    metadata:
      labels:
        app: hello-world-app
    spec:
      containers:
      - name: hello-world-app
        image: hello-world-app:latest
        ports:
        - containerPort: 8501
        env:
        - name: APP_PORT
          value: "8501"
        - name: ENVIRONMENT
          value: "production"
        livenessProbe:
          httpGet:
            path: /_stcore/health
            port: 8501
          initialDelaySeconds: 5
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /_stcore/health
            port: 8501
          initialDelaySeconds: 5
          periodSeconds: 10
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: hello-world-app-service
spec:
  selector:
    app: hello-world-app
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8501
  type: LoadBalancer
```

**Deploy to Kubernetes:**

```bash
kubectl apply -f k8s/deployment.yaml
kubectl get pods
kubectl get services
```

## Production Considerations

### Security

**1. Non-root User**
- Container runs as user `appuser` (UID 1001)
- No root privileges required

**2. Environment Variables**
- Never commit `.env` to version control
- Use secrets management (AWS Secrets Manager, Kubernetes Secrets)

**3. Network Security**
- Use HTTPS in production (reverse proxy)
- Implement rate limiting
- Configure firewall rules

### Performance

**1. Resource Limits**

```bash
# Docker
docker run -d \
  --name hello-world-app \
  --memory="512m" \
  --cpus="0.5" \
  -p 8501:8501 \
  hello-world-app:latest
```

**2. Caching**
- Streamlit caching enabled
- Static assets cached

**3. Optimization**
- Multi-stage Docker build
- Minimal base image (UBI)
- Optimized dependencies

### High Availability

**1. Multiple Instances**

```bash
# Run multiple containers
for i in {1..3}; do
  docker run -d \
    --name hello-world-app-$i \
    -p 850$i:8501 \
    hello-world-app:latest
done
```

**2. Load Balancer**

Use nginx as reverse proxy:

```nginx
upstream hello_world {
    server localhost:8501;
    server localhost:8502;
    server localhost:8503;
}

server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://hello_world;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

### Backup and Recovery

**1. Configuration Backup**

```bash
# Backup .env
cp .env .env.backup

# Backup with timestamp
cp .env .env.$(date +%Y%m%d_%H%M%S)
```

**2. Container Image Backup**

```bash
# Save image
docker save hello-world-app:latest > hello-world-app.tar

# Load image
docker load < hello-world-app.tar
```

## Scaling

### Horizontal Scaling

**Docker Swarm:**

```bash
# Initialize swarm
docker swarm init

# Create service
docker service create \
  --name hello-world-app \
  --replicas 3 \
  -p 8501:8501 \
  hello-world-app:latest

# Scale service
docker service scale hello-world-app=5
```

**Kubernetes:**

```bash
# Scale deployment
kubectl scale deployment hello-world-app --replicas=5

# Auto-scaling
kubectl autoscale deployment hello-world-app \
  --min=2 --max=10 --cpu-percent=80
```

### Vertical Scaling

Increase container resources:

```bash
docker run -d \
  --name hello-world-app \
  --memory="1g" \
  --cpus="1.0" \
  -p 8501:8501 \
  hello-world-app:latest
```

## Monitoring

### Health Checks

**Container Health:**

```bash
# Check health status
docker inspect --format='{{.State.Health.Status}}' hello-world-app

# View health check logs
docker inspect --format='{{json .State.Health}}' hello-world-app | jq
```

**Application Health:**

```bash
# Health endpoint
curl http://localhost:8501/_stcore/health

# Expected response: 200 OK
```

### Logging

**View Logs:**

```bash
# Docker logs
docker logs hello-world-app
docker logs -f hello-world-app --tail 100

# Kubernetes logs
kubectl logs -f deployment/hello-world-app
```

**Log Aggregation:**

Configure log shipping to:
- ELK Stack (Elasticsearch, Logstash, Kibana)
- CloudWatch (AWS)
- Stackdriver (GCP)

### Metrics

**Container Metrics:**

```bash
# Docker stats
docker stats hello-world-app

# Detailed metrics
docker inspect hello-world-app
```

**Application Metrics:**

Integrate with:
- Prometheus
- Grafana
- DataDog

## Troubleshooting

### Container Won't Start

```bash
# Check logs
docker logs hello-world-app

# Check events
docker events --filter container=hello-world-app

# Inspect container
docker inspect hello-world-app
```

### Port Already in Use

```bash
# Find process using port
lsof -i :8501
netstat -tulpn | grep 8501

# Kill process
kill -9 <PID>

# Or use different port
docker run -p 8502:8501 hello-world-app:latest
```

### Health Check Failing

```bash
# Check health endpoint manually
curl http://localhost:8501/_stcore/health

# Check container logs
docker logs hello-world-app

# Restart container
docker restart hello-world-app
```

### High Memory Usage

```bash
# Check memory usage
docker stats hello-world-app

# Set memory limit
docker update --memory="512m" hello-world-app

# Restart with limit
docker stop hello-world-app
docker rm hello-world-app
docker run -d --memory="512m" -p 8501:8501 hello-world-app:latest
```

## Rollback

### Container Rollback

```bash
# Stop current version
docker stop hello-world-app
docker rm hello-world-app

# Deploy previous version
docker run -d \
  --name hello-world-app \
  -p 8501:8501 \
  hello-world-app:v1.0.0  # Previous version
```

### Kubernetes Rollback

```bash
# View rollout history
kubectl rollout history deployment/hello-world-app

# Rollback to previous version
kubectl rollout undo deployment/hello-world-app

# Rollback to specific revision
kubectl rollout undo deployment/hello-world-app --to-revision=2
```

## Quick Reference

### Essential Commands

```bash
# Build
./scripts/build.sh v1.0.0

# Deploy
./scripts/deploy.sh v1.0.0

# Logs
docker logs -f hello-world-app

# Health
curl http://localhost:8501/_stcore/health

# Stop
docker stop hello-world-app

# Remove
docker rm hello-world-app
```

---

**Deploy with confidence! 🚀**