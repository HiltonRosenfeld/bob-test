#!/bin/bash
# Run the Hello World Application locally

set -e  # Exit on error

echo "=========================================="
echo "Starting Hello World Application"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Error: Virtual environment not found"
    echo "   Please run ./scripts/setup.sh first"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Load environment variables
if [ -f ".env" ]; then
    echo "Loading environment variables from .env..."
    export $(cat .env | grep -v '^#' | xargs)
    echo "✅ Environment variables loaded"
else
    echo "⚠️  No .env file found, using defaults"
fi
echo ""

# Get port from environment or use default
PORT=${APP_PORT:-8501}

echo "Starting Streamlit application..."
echo "Application will be available at: http://localhost:$PORT"
echo ""
echo "Press Ctrl+C to stop the application"
echo "=========================================="
echo ""

# Run the application
streamlit run src/app.py \
    --server.port=$PORT \
    --server.address=0.0.0.0 \
    --server.headless=false

# Made with Bob
