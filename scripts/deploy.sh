#!/bin/bash
# Deploy Hello World Application container

set -e  # Exit on error

echo "=========================================="
echo "Deploying Hello World Application"
echo "=========================================="
echo ""

# Get version and port from arguments or use defaults
VERSION=${1:-latest}
PORT=${2:-8501}
CONTAINER_NAME="hello-world-app"

echo "Deployment configuration:"
echo "  Image: hello-world-app:$VERSION"
echo "  Port: $PORT"
echo "  Container name: $CONTAINER_NAME"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Error: Docker is not installed"
    echo "   Please install Docker first"
    exit 1
fi

# Check if Docker daemon is running
if ! docker info &> /dev/null; then
    echo "❌ Error: Docker daemon is not running"
    echo "   Please start Docker first"
    exit 1
fi

# Check if image exists
if ! docker image inspect hello-world-app:$VERSION &> /dev/null; then
    echo "❌ Error: Image hello-world-app:$VERSION not found"
    echo "   Please build the image first:"
    echo "   ./scripts/build.sh $VERSION"
    exit 1
fi

# Stop and remove existing container if it exists
if docker ps -a --format '{{.Names}}' | grep -q "^${CONTAINER_NAME}$"; then
    echo "Stopping existing container..."
    docker stop $CONTAINER_NAME 2>/dev/null || true
    echo "Removing existing container..."
    docker rm $CONTAINER_NAME 2>/dev/null || true
    echo "✅ Existing container removed"
    echo ""
fi

# Load environment variables if .env exists
ENV_FILE=""
if [ -f ".env" ]; then
    echo "Using environment variables from .env file"
    ENV_FILE="--env-file .env"
fi

# Run the container
echo "Starting container..."
docker run -d \
    --name $CONTAINER_NAME \
    -p $PORT:8501 \
    $ENV_FILE \
    --restart unless-stopped \
    hello-world-app:$VERSION

DEPLOY_EXIT_CODE=$?

echo ""
echo "=========================================="

if [ $DEPLOY_EXIT_CODE -eq 0 ]; then
    echo "✅ Container deployed successfully!"
    echo ""
    echo "Application is running:"
    echo "  URL: http://localhost:$PORT"
    echo "  Container: $CONTAINER_NAME"
    echo ""
    echo "Container status:"
    docker ps --filter "name=$CONTAINER_NAME" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
    echo ""
    echo "Useful commands:"
    echo "  View logs:    docker logs $CONTAINER_NAME"
    echo "  Follow logs:  docker logs -f $CONTAINER_NAME"
    echo "  Stop:         docker stop $CONTAINER_NAME"
    echo "  Restart:      docker restart $CONTAINER_NAME"
    echo "  Remove:       docker rm -f $CONTAINER_NAME"
    echo ""
    echo "Health check:"
    echo "  The container includes a health check that runs every 30 seconds"
    echo "  Check status: docker inspect --format='{{.State.Health.Status}}' $CONTAINER_NAME"
else
    echo "❌ Container deployment failed"
    echo ""
    echo "Please review the output above for details"
    exit 1
fi

echo "=========================================="

# Made with Bob
