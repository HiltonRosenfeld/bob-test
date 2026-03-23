#!/bin/bash
# Build Docker container for Hello World Application

set -e  # Exit on error

echo "=========================================="
echo "Building Docker Container"
echo "=========================================="
echo ""

# Get version from argument or use 'latest'
VERSION=${1:-latest}

echo "Building container image..."
echo "Image: hello-world-app:$VERSION"
echo "Base: Red Hat UBI 9 with Python 3.12"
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

echo "Building image..."
docker build \
    -t hello-world-app:$VERSION \
    -t hello-world-app:latest \
    --build-arg BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ') \
    --build-arg VERSION=$VERSION \
    .

BUILD_EXIT_CODE=$?

echo ""
echo "=========================================="

if [ $BUILD_EXIT_CODE -eq 0 ]; then
    echo "✅ Container built successfully!"
    echo ""
    echo "Image tags:"
    echo "  - hello-world-app:$VERSION"
    echo "  - hello-world-app:latest"
    echo ""
    echo "Image details:"
    docker images hello-world-app:$VERSION
    echo ""
    echo "To run the container:"
    echo "  ./scripts/deploy.sh $VERSION"
    echo ""
    echo "Or manually:"
    echo "  docker run -p 8501:8501 hello-world-app:$VERSION"
else
    echo "❌ Container build failed"
    echo ""
    echo "Please review the output above for details"
    exit 1
fi

echo "=========================================="

# Made with Bob
