# Quick Start Guide 🚀

Get the Hello World Application running in less than 5 minutes!

**Platform**: Tested and verified on macOS. Compatible with Linux.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.12** or higher
- **Git** for cloning the repository
- **Docker** (optional, for container deployment)

**Note**: The setup script automatically creates a virtual environment with Python 3.12 using `uv`.

### Check Prerequisites

```bash
# Check Python version
python3 --version
# Should show: Python 3.12.x or higher

# Check Git
git --version

# Check Docker (optional)
docker --version
```

## Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/hello-world-app.git
cd hello-world-app
```

## Step 2: Run Setup

The setup script will:
- Install `uv` (Python package manager)
- Create a virtual environment
- Install all dependencies
- Create configuration files

```bash
./scripts/setup.sh
```

**Expected output:**
```
==========================================
Hello World Application - Setup
==========================================

✅ Python version: 3.12.x
✅ uv installed successfully
✅ Virtual environment created
✅ Virtual environment activated
✅ Dependencies installed
✅ .env file created
✅ Scripts are now executable

==========================================
✅ Setup completed successfully!
==========================================
```

## Step 3: Start the Application

```bash
./scripts/run.sh
```

**Expected output:**
```
==========================================
Starting Hello World Application
==========================================

✅ Virtual environment activated
✅ Environment variables loaded
Starting Streamlit application...
Application will be available at: http://localhost:8501

You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

## Step 4: Use the Application

1. **Open your browser** and navigate to `http://localhost:8501`

2. **Enter a message** in the text input field
   - Example: "from Python"

3. **Click the "Send" button**

4. **See your greeting!**
   - Output: "Hello World from Python"

### Example Usage

![Application Screenshot](../docs/images/app-screenshot.png)

**Try these examples:**
- Input: `from Python` → Output: `Hello World from Python`
- Input: `everyone!` → Output: `Hello World everyone!`
- Input: `` (empty) → Output: `Hello World`

## Step 5: Stop the Application

Press `Ctrl+C` in the terminal where the application is running.

---

## Alternative: Run with Docker 🐳

If you prefer to run the application in a container:

### Build the Container

```bash
./scripts/build.sh v1.0.0
```

### Deploy the Container

```bash
./scripts/deploy.sh v1.0.0
```

### Access the Application

Open your browser and navigate to `http://localhost:8501`

### Stop the Container

```bash
docker stop hello-world-app
```

---

## Running Tests

Verify everything works correctly by running the test suite:

```bash
./scripts/test.sh
```

**Expected output:**
```
==========================================
Running Tests with Coverage
==========================================

✅ All tests passed!
✅ Coverage requirement met (≥85%)

Coverage report generated:
  - HTML: htmlcov/index.html
  - XML: coverage.xml
```

---

## Troubleshooting

### Issue: Python version too old

**Error:** `Python 3.12 or higher is required`

**Solution:**
1. Install Python 3.12 from [python.org](https://www.python.org/downloads/)
2. Or use pyenv: `pyenv install 3.12.0 && pyenv local 3.12.0`

### Issue: Port 8501 already in use

**Error:** `Address already in use`

**Solution:**
1. Stop any other Streamlit applications
2. Or use a different port: `APP_PORT=8502 ./scripts/run.sh`

### Issue: Virtual environment not found

**Error:** `Virtual environment not found`

**Solution:**
Run the setup script again: `./scripts/setup.sh`

### Issue: Dependencies not installed

**Error:** `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**
1. Activate virtual environment: `source .venv/bin/activate`
2. Install dependencies: `uv pip install -e ".[dev]"`

### Issue: Docker build fails

**Error:** `Cannot connect to Docker daemon`

**Solution:**
1. Start Docker Desktop
2. Verify Docker is running: `docker info`

---

## Next Steps

Now that you have the application running:

1. **Explore the code** - Check out `src/app.py` and `src/core/message_handler.py`
2. **Run tests** - Execute `./scripts/test.sh` to see the test suite
3. **Read documentation** - Check out [DEVELOPMENT.md](DEVELOPMENT.md) for development guidelines
4. **Try containerization** - Build and deploy with Docker
5. **Customize** - Modify the greeting message or add new features

---

## Quick Reference

### Essential Commands

```bash
# Setup
./scripts/setup.sh

# Run locally
./scripts/run.sh

# Run tests
./scripts/test.sh

# Build container
./scripts/build.sh v1.0.0

# Deploy container
./scripts/deploy.sh v1.0.0

# Stop container
docker stop hello-world-app
```

### File Locations

- **Application code**: `src/app.py`
- **Business logic**: `src/core/message_handler.py`
- **Configuration**: `src/config/settings.py`
- **Tests**: `tests/`
- **Environment variables**: `.env`

### Useful Links

- [Main README](../README.md)
- [Development Guide](DEVELOPMENT.md)
- [Testing Guide](TESTING.md)
- [Deployment Guide](DEPLOYMENT.md)
- [Architecture Documentation](ARCHITECTURE.md)

---

## Getting Help

If you encounter any issues:

1. Check the [Troubleshooting](#troubleshooting) section above
2. Review the full documentation in the `docs/` directory
3. Open an issue on GitHub
4. Check the logs: `docker logs hello-world-app` (for container)

---

**Congratulations! 🎉** You now have the Hello World Application running!