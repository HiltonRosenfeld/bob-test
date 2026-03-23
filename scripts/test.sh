#!/bin/bash
# Run tests with coverage for Hello World Application

set -e  # Exit on error

echo "=========================================="
echo "Running Tests with Coverage"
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

# Run tests with coverage
echo "Running pytest with coverage..."
echo "Target: ≥85% code coverage"
echo ""

pytest tests/ \
    --cov=src \
    --cov-report=html \
    --cov-report=term-missing \
    --cov-report=xml \
    --cov-fail-under=85 \
    -v

TEST_EXIT_CODE=$?

echo ""
echo "=========================================="

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo "✅ All tests passed!"
    echo "✅ Coverage requirement met (≥85%)"
    echo ""
    echo "Coverage report generated:"
    echo "  - HTML: htmlcov/index.html"
    echo "  - XML: coverage.xml"
    echo ""
    echo "To view HTML report:"
    echo "  open htmlcov/index.html"
else
    echo "❌ Tests failed or coverage below 85%"
    echo ""
    echo "Please review the output above for details"
    exit 1
fi

echo "=========================================="

# Made with Bob
