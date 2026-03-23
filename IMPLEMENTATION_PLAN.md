# Hello World Application - Implementation Plan

## 1. Project Overview

### Application Purpose
A simple web application that accepts user input and responds with "Hello World" concatenated with the user's message.

**Example Flow:**
- User Input: "from Python"
- System Output: "Hello World from Python"

### Technical Stack
- **Language**: Python 3.12
- **Virtual Environment**: uv
- **UI Framework**: Streamlit
- **Container Base**: Red Hat Universal Base Image (UBI)
- **Version Control**: GitHub
- **Automation**: Bash scripts
- **Architecture**: 12-Factor App principles

---

## 2. Project Structure

```
hello-world-app/
├── .github/
│   └── workflows/
│       └── ci.yml                 # GitHub Actions CI/CD
├── src/
│   ├── __init__.py
│   ├── app.py                     # Main Streamlit application
│   ├── core/
│   │   ├── __init__.py
│   │   └── message_handler.py    # Business logic
│   └── config/
│       ├── __init__.py
│       └── settings.py            # Configuration management
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   └── test_message_handler.py
│   └── integration/
│       ├── __init__.py
│       └── test_app.py
├── scripts/
│   ├── setup.sh                   # Environment setup
│   ├── run.sh                     # Run locally
│   ├── test.sh                    # Run tests with coverage
│   ├── build.sh                   # Build container
│   └── deploy.sh                  # Deploy container
├── docs/
│   ├── QUICKSTART.md
│   ├── DEVELOPMENT.md
│   ├── TESTING.md
│   ├── DEPLOYMENT.md
│   └── ARCHITECTURE.md
├── .env.example                   # Environment variables template
├── .gitignore
├── Dockerfile                     # UBI-based container
├── pyproject.toml                 # Project metadata and dependencies
├── README.md                      # Main documentation
└── LICENSE

```

---

## 3. Application Architecture

### 3.1 Static System Architecture

```mermaid
graph TB
    subgraph "User Interface Layer"
        UI[Streamlit UI]
    end
    
    subgraph "Application Layer"
        APP[app.py<br/>Main Application]
        HANDLER[message_handler.py<br/>Business Logic]
    end
    
    subgraph "Configuration Layer"
        CONFIG[settings.py<br/>Configuration]
        ENV[.env<br/>Environment Variables]
    end
    
    subgraph "Infrastructure"
        CONTAINER[Docker Container<br/>UBI Base Image]
        PORT[Port 8501]
    end
    
    UI --> APP
    APP --> HANDLER
    APP --> CONFIG
    CONFIG --> ENV
    APP -.runs in.-> CONTAINER
    CONTAINER -.exposes.-> PORT
    
    style UI fill:#e1f5ff
    style APP fill:#fff4e1
    style HANDLER fill:#fff4e1
    style CONFIG fill:#f0f0f0
    style CONTAINER fill:#e8f5e9
```

### 3.2 Dynamic User Interaction Flow

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit UI
    participant App as app.py
    participant Handler as MessageHandler
    participant Config as Settings
    
    User->>UI: Opens application
    UI->>App: Initialize
    App->>Config: Load configuration
    Config-->>App: Return settings
    App->>UI: Render input form
    UI-->>User: Display input field
    
    User->>UI: Enters message
    UI->>App: Submit message
    App->>Handler: process_message(user_input)
    Handler->>Handler: Validate input
    Handler->>Handler: Concatenate "Hello World" + input
    Handler-->>App: Return formatted message
    App->>UI: Display result
    UI-->>User: Show "Hello World [message]"
```

### 3.3 Component Breakdown

#### **UI Layer (Streamlit)**
- Input text field for user message
- Submit button
- Output display area
- Error handling display

#### **Business Logic Layer**
- `MessageHandler` class:
  - `process_message(input: str) -> str`: Core logic
  - Input validation
  - Message concatenation
  - Error handling

#### **Configuration Layer**
- Environment-based settings
- Port configuration
- Logging configuration
- Feature flags (if needed)

---

## 4. 12-Factor App Implementation

### Factor 1: Codebase
- **Implementation**: Single Git repository on GitHub
- **Strategy**: One codebase tracked in version control, multiple deploys (local, container, cloud)

### Factor 2: Dependencies
- **Implementation**: `pyproject.toml` with explicit dependencies
- **Tools**: uv for dependency management
- **Key Dependencies**:
  ```toml
  [project]
  dependencies = [
      "streamlit>=1.31.0",
      "python-dotenv>=1.0.0",
  ]
  
  [project.optional-dependencies]
  dev = [
      "pytest>=8.0.0",
      "pytest-cov>=4.1.0",
      "ruff>=0.2.0",
  ]
  ```

### Factor 3: Config
- **Implementation**: Environment variables via `.env` file
- **Configuration Items**:
  - `APP_PORT`: Application port (default: 8501)
  - `APP_HOST`: Host address (default: 0.0.0.0)
  - `LOG_LEVEL`: Logging level (default: INFO)
  - `APP_TITLE`: Application title

### Factor 4: Backing Services
- **Implementation**: Treat any future services (databases, caches) as attached resources
- **Current State**: No backing services required for MVP

### Factor 5: Build, Release, Run
- **Build**: `scripts/build.sh` creates container image
- **Release**: Tag with version number
- **Run**: `scripts/run.sh` or `scripts/deploy.sh`

### Factor 6: Processes
- **Implementation**: Stateless application
- **Strategy**: No session state stored in memory; use Streamlit session state only for UI

### Factor 7: Port Binding
- **Implementation**: Self-contained service exposing port 8501
- **Configuration**: Port configurable via environment variable

### Factor 8: Concurrency
- **Implementation**: Scale horizontally by running multiple container instances
- **Strategy**: Stateless design enables easy scaling

### Factor 9: Disposability
- **Implementation**: Fast startup (<5 seconds), graceful shutdown
- **Strategy**: Minimal initialization, proper signal handling

### Factor 10: Dev/Prod Parity
- **Implementation**: Same container image for all environments
- **Strategy**: Environment-specific configuration only

### Factor 11: Logs
- **Implementation**: Logs to stdout/stderr
- **Strategy**: Streamlit's built-in logging + Python logging module

### Factor 12: Admin Processes
- **Implementation**: One-off tasks via scripts
- **Examples**: Database migrations (future), data imports

---

## 5. Testing Strategy (85% Coverage Target)

### 5.1 Test Structure

#### Unit Tests (`tests/unit/`)
- **test_message_handler.py**:
  - Test message concatenation
  - Test empty input handling
  - Test special characters
  - Test very long inputs
  - Test whitespace handling
  - Test None input
  
**Coverage Target**: 100% of business logic

#### Integration Tests (`tests/integration/`)
- **test_app.py**:
  - Test Streamlit app initialization
  - Test UI component rendering
  - Test end-to-end message flow
  - Test configuration loading
  
**Coverage Target**: 80% of application code

### 5.2 Test Execution Plan

```bash
# Run all tests with coverage
./scripts/test.sh

# Expected output:
# - All tests pass
# - Coverage report showing ≥85%
# - HTML coverage report generated
```

### 5.3 Coverage Configuration

**pyproject.toml**:
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = [
    "--cov=src",
    "--cov-report=html",
    "--cov-report=term-missing",
    "--cov-fail-under=85",
]
```

### 5.4 Test Cases

| Test Case | Type | Description | Expected Result |
|-----------|------|-------------|-----------------|
| TC001 | Unit | Valid message input | Returns "Hello World [message]" |
| TC002 | Unit | Empty string input | Returns "Hello World " or error |
| TC003 | Unit | None input | Raises ValueError or returns default |
| TC004 | Unit | Special characters | Handles correctly |
| TC005 | Unit | Very long input (>1000 chars) | Handles or truncates |
| TC006 | Integration | App initialization | App starts successfully |
| TC007 | Integration | UI rendering | All components visible |
| TC008 | Integration | End-to-end flow | User input → correct output |
| TC009 | Integration | Config loading | Settings loaded correctly |

---

## 6. Containerization Strategy

### 6.1 Dockerfile Design

```dockerfile
# Multi-stage build for optimization
FROM registry.access.redhat.com/ubi9/python-312:latest AS builder

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml ./

# Install uv and dependencies
RUN pip install uv && \
    uv pip install --system -e .

# Final stage
FROM registry.access.redhat.com/ubi9/python-312:latest

# Set working directory
WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY src/ ./src/

# Create non-root user
RUN useradd -m -u 1001 appuser && \
    chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Run application
CMD ["streamlit", "run", "src/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 6.2 Container Security
- Non-root user execution
- Minimal base image (UBI)
- No unnecessary packages
- Health checks enabled
- Resource limits defined

### 6.3 Build and Run Commands

```bash
# Build
docker build -t hello-world-app:latest .

# Run
docker run -p 8501:8501 --name hello-world hello-world-app:latest

# Run with environment variables
docker run -p 8501:8501 --env-file .env hello-world-app:latest
```

---

## 7. Automation Scripts

### 7.1 setup.sh
```bash
#!/bin/bash
# Install uv, create virtual environment, install dependencies

set -e

echo "Setting up Hello World application..."

# Check Python version
python_version=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
if [ "$python_version" != "3.12" ]; then
    echo "Error: Python 3.12 required"
    exit 1
fi

# Install uv
pip install uv

# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"

# Copy environment template
cp .env.example .env

echo "Setup complete! Run './scripts/run.sh' to start the application."
```

### 7.2 run.sh
```bash
#!/bin/bash
# Run the application locally

set -e

source .venv/bin/activate
streamlit run src/app.py
```

### 7.3 test.sh
```bash
#!/bin/bash
# Run tests with coverage

set -e

source .venv/bin/activate
pytest tests/ \
    --cov=src \
    --cov-report=html \
    --cov-report=term-missing \
    --cov-fail-under=85

echo "Coverage report generated in htmlcov/index.html"
```

### 7.4 build.sh
```bash
#!/bin/bash
# Build Docker container

set -e

VERSION=${1:-latest}
docker build -t hello-world-app:$VERSION .
echo "Container built: hello-world-app:$VERSION"
```

### 7.5 deploy.sh
```bash
#!/bin/bash
# Deploy container locally

set -e

VERSION=${1:-latest}
PORT=${2:-8501}

# Stop existing container
docker stop hello-world 2>/dev/null || true
docker rm hello-world 2>/dev/null || true

# Run new container
docker run -d \
    -p $PORT:8501 \
    --name hello-world \
    --env-file .env \
    hello-world-app:$VERSION

echo "Application deployed at http://localhost:$PORT"
```

---

## 8. Documentation Plan

### 8.1 README.md
- Project overview
- Quick start (3-step process)
- Features
- Architecture diagram
- Links to detailed docs
- License information

### 8.2 QUICKSTART.md
**Target**: First-time user running app in <5 minutes

**Content**:
1. Prerequisites check
2. Clone repository
3. Run setup script
4. Start application
5. Access UI
6. Test functionality
7. Troubleshooting common issues

### 8.3 DEVELOPMENT.md
- Development environment setup
- Code structure explanation
- Adding new features
- Running tests locally
- Code style guidelines (Ruff)
- Contribution guidelines

### 8.4 TESTING.md
- Test structure overview
- Running specific tests
- Writing new tests
- Coverage requirements
- CI/CD integration

### 8.5 DEPLOYMENT.md
- Container deployment
- Environment variables
- Scaling strategies
- Monitoring and logging
- Production considerations

### 8.6 ARCHITECTURE.md
- Detailed architecture explanation
- 12-Factor App implementation
- Component interactions
- Design decisions
- Future enhancements

---

## 9. Implementation Phases

### Phase 1: Project Setup (Day 1)
- [x] Create GitHub repository
- [ ] Initialize project structure
- [ ] Set up pyproject.toml
- [ ] Create .gitignore
- [ ] Add LICENSE

### Phase 2: Core Application (Day 1-2)
- [ ] Implement MessageHandler class
- [ ] Create Streamlit UI
- [ ] Add configuration management
- [ ] Implement error handling

### Phase 3: Testing (Day 2)
- [ ] Write unit tests
- [ ] Write integration tests
- [ ] Configure coverage reporting
- [ ] Verify 85% coverage

### Phase 4: Containerization (Day 2-3)
- [ ] Create Dockerfile with UBI base
- [ ] Implement multi-stage build
- [ ] Add health checks
- [ ] Test container locally

### Phase 5: Automation (Day 3)
- [ ] Create setup.sh
- [ ] Create run.sh
- [ ] Create test.sh
- [ ] Create build.sh
- [ ] Create deploy.sh
- [ ] Make all scripts executable

### Phase 6: Documentation (Day 3-4)
- [ ] Write README.md
- [ ] Write QUICKSTART.md
- [ ] Write DEVELOPMENT.md
- [ ] Write TESTING.md
- [ ] Write DEPLOYMENT.md
- [ ] Write ARCHITECTURE.md

### Phase 7: CI/CD (Day 4)
- [ ] Set up GitHub Actions
- [ ] Configure automated testing
- [ ] Configure automated builds
- [ ] Add status badges

### Phase 8: Final Review (Day 4)
- [ ] Test all scripts
- [ ] Verify documentation
- [ ] Test quick start guide
- [ ] Final code review
- [ ] Tag v1.0.0 release

---

## 10. Success Criteria Checklist

- [ ] Application runs locally with `./scripts/run.sh`
- [ ] Application runs in container with `./scripts/deploy.sh`
- [ ] All tests pass with ≥85% code coverage
- [ ] First-time user can run app in <5 minutes using QUICKSTART.md
- [ ] All 12-Factor App principles implemented
- [ ] All automation scripts work without manual intervention
- [ ] Static architecture diagram clearly shows components
- [ ] Dynamic flow diagram clearly shows user interactions
- [ ] Container based on UBI image
- [ ] Python 3.12 used throughout
- [ ] uv manages virtual environment
- [ ] Streamlit UI functional and user-friendly
- [ ] GitHub repository properly configured
- [ ] All documentation complete and accurate

---

## 11. Risk Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| UBI image compatibility issues | High | Test early, have fallback to standard Python image |
| Coverage below 85% | Medium | Write comprehensive tests from start |
| Streamlit version conflicts | Low | Pin exact versions in pyproject.toml |
| Script compatibility across OS | Medium | Test on Linux/macOS, document Windows alternatives |
| Container size too large | Low | Use multi-stage builds, minimize layers |

---

## 12. Future Enhancements

- Add input validation UI feedback
- Implement message history
- Add multiple greeting options
- Internationalization support
- API endpoint for programmatic access
- Database integration for message logging
- User authentication
- Rate limiting
- Metrics and monitoring
- Kubernetes deployment manifests

---

## 13. Quick Reference Commands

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
./scripts/deploy.sh v1.0.0 8501

# Access application
open http://localhost:8501
```

---

**Plan Version**: 1.0  
**Last Updated**: 2026-03-23  
**Status**: Ready for Implementation