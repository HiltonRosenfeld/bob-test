#!/bin/bash
# Setup script for Hello World Application
# Installs dependencies and prepares the development environment

set -e  # Exit on error

echo "=========================================="
echo "Hello World Application - Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}' | cut -d'.' -f1,2)
required_version="3.12"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Error: Python 3.12 or higher is required"
    echo "   Current version: $python_version"
    exit 1
fi

echo "✅ Python version: $python_version"
echo ""

# Check if uv is installed, if not install it
echo "Checking for uv..."
if ! command -v uv &> /dev/null; then
    echo "Installing uv..."
    pip install uv
    echo "✅ uv installed successfully"
else
    echo "✅ uv is already installed"
fi
echo ""

# Create virtual environment with Python 3.12
echo "Creating virtual environment with Python 3.12..."
if [ -d ".venv" ]; then
    echo "⚠️  Virtual environment already exists, skipping creation"
else
    uv venv --python 3.12
    echo "✅ Virtual environment created with Python 3.12"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
uv pip install -e ".[dev]"
echo "✅ Dependencies installed"
echo ""

# Create .env file from template if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
else
    echo "⚠️  .env file already exists, skipping"
fi
echo ""

# Make scripts executable
echo "Making scripts executable..."
chmod +x scripts/*.sh
echo "✅ Scripts are now executable"
echo ""

echo "=========================================="
echo "✅ Setup completed successfully!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "  1. Activate the virtual environment:"
echo "     source .venv/bin/activate"
echo ""
echo "  2. Run the application:"
echo "     ./scripts/run.sh"
echo ""
echo "  3. Run tests:"
echo "     ./scripts/test.sh"
echo ""
echo "  4. Build container:"
echo "     ./scripts/build.sh"
echo ""

# Made with Bob
