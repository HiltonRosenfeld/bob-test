# Architecture Documentation 🏗️

Comprehensive technical architecture documentation for the Hello World Application.

## Table of Contents

- [System Overview](#system-overview)
- [Architecture Diagrams](#architecture-diagrams)
- [Component Design](#component-design)
- [12-Factor App Implementation](#12-factor-app-implementation)
- [Data Flow](#data-flow)
- [Technology Stack](#technology-stack)
- [Design Decisions](#design-decisions)
- [Security Architecture](#security-architecture)
- [Scalability](#scalability)

## System Overview

The Hello World Application is a production-ready web application that demonstrates modern software engineering practices. Despite its simple functionality (concatenating "Hello World" with user input), it showcases enterprise-grade architecture, comprehensive testing, and deployment strategies.

### Key Characteristics

- **Stateless**: No persistent state between requests
- **Containerized**: Runs in Docker containers
- **Testable**: ≥85% code coverage
- **Configurable**: Environment-based configuration
- **Scalable**: Horizontal scaling ready
- **Secure**: Non-root execution, input validation

## Architecture Diagrams

### Static System Architecture

```mermaid
graph TB
    subgraph "Presentation Layer"
        UI[Streamlit UI<br/>User Interface]
    end
    
    subgraph "Application Layer"
        APP[app.py<br/>Main Application<br/>- UI Logic<br/>- Session Management<br/>- Error Handling]
        HANDLER[message_handler.py<br/>Business Logic<br/>- Message Processing<br/>- Input Validation<br/>- Core Functionality]
    end
    
    subgraph "Configuration Layer"
        CONFIG[settings.py<br/>Configuration Management<br/>- Environment Loading<br/>- Settings Validation]
        ENV[.env<br/>Environment Variables<br/>- APP_PORT<br/>- APP_HOST<br/>- LOG_LEVEL]
    end
    
    subgraph "Infrastructure Layer"
        CONTAINER[Docker Container<br/>UBI 9 + Python 3.12<br/>- Non-root User<br/>- Health Checks<br/>- Resource Limits]
        PORT[Port 8501<br/>HTTP/WebSocket]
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
    style PORT fill:#ffe1e1
```

### Dynamic User Interaction Flow

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Streamlit as Streamlit UI
    participant App as app.py
    participant Handler as MessageHandler
    participant Config as Settings
    
    User->>Browser: Open http://localhost:8501
    Browser->>Streamlit: HTTP Request
    Streamlit->>App: Initialize Application
    App->>Config: Load Configuration
    Config-->>App: Return Settings
    App->>Handler: Create MessageHandler
    Handler-->>App: Handler Instance
    App->>Streamlit: Render UI
    Streamlit-->>Browser: HTML/JS
    Browser-->>User: Display Interface
    
    User->>Browser: Enter "from Python"
    Browser->>Streamlit: Submit Form
    Streamlit->>App: Form Submission Event
    App->>Handler: validate_input("from Python")
    Handler-->>App: True (valid)
    App->>Handler: process_message("from Python")
    Handler->>Handler: Concatenate "Hello World" + input
    Handler-->>App: "Hello World from Python"
    App->>Streamlit: Display Result
    Streamlit-->>Browser: Update UI
    Browser-->>User: Show "Hello World from Python"
```

### Container Architecture

```mermaid
graph LR
    subgraph "Docker Container"
        subgraph "User Space (UID 1001)"
            APP[Application<br/>Streamlit + Python]
            VENV[Virtual Environment<br/>.venv]
        end
        
        subgraph "System"
            UBI[UBI 9 Base Image<br/>Python 3.12]
            HEALTH[Health Check<br/>/_stcore/health]
        end
    end
    
    HOST[Host System] -->|Port 8501| APP
    APP --> VENV
    APP --> UBI
    APP --> HEALTH
    
    style APP fill:#e1f5ff
    style VENV fill:#f0f0f0
    style UBI fill:#e8f5e9
    style HEALTH fill:#fff4e1
```

## Component Design

### 1. Presentation Layer (UI)

**File**: `src/app.py`

**Responsibilities**:
- Render Streamlit UI components
- Handle user interactions
- Manage session state
- Display results and errors
- Provide user feedback

**Key Functions**:
```python
def initialize_app() -> None:
    """Initialize Streamlit configuration"""

def main() -> None:
    """Main application entry point"""
```

**Design Patterns**:
- **MVC Pattern**: View layer
- **Session State**: Streamlit session management
- **Error Handling**: Try-except blocks with user-friendly messages

### 2. Business Logic Layer

**File**: `src/core/message_handler.py`

**Responsibilities**:
- Core message processing logic
- Input validation
- Business rules enforcement
- Error handling

**Key Class**:
```python
class MessageHandler:
    GREETING = "Hello World"
    MAX_MESSAGE_LENGTH = 1000
    
    def process_message(self, user_input: str) -> str:
        """Process and return greeting"""
    
    def validate_input(self, user_input: str) -> bool:
        """Validate user input"""
    
    def get_greeting(self) -> str:
        """Return base greeting"""
```

**Design Patterns**:
- **Single Responsibility**: One class, one purpose
- **Validation**: Input validation before processing
- **Immutability**: Constants for configuration

### 3. Configuration Layer

**File**: `src/config/settings.py`

**Responsibilities**:
- Load environment variables
- Provide configuration to application
- Validate settings
- Environment detection

**Key Class**:
```python
class Settings:
    app_port: int
    app_host: str
    app_title: str
    log_level: str
    environment: str
    
    def is_production(self) -> bool
    def is_development(self) -> bool
```

**Design Patterns**:
- **Singleton**: Global settings instance
- **Environment-based Config**: 12-Factor App principle
- **Type Safety**: Type hints for all attributes

## 12-Factor App Implementation

### I. Codebase

**Implementation**: Single Git repository

```
hello-world-app/
├── src/          # Application code
├── tests/        # Test suite
├── scripts/      # Automation
└── docs/         # Documentation
```

**Benefits**:
- Single source of truth
- Easy to clone and deploy
- Version controlled

### II. Dependencies

**Implementation**: `pyproject.toml` with explicit dependencies

```toml
[project]
dependencies = [
    "streamlit>=1.31.0",
    "python-dotenv>=1.0.0",
]
```

**Benefits**:
- Reproducible builds
- No implicit dependencies
- Version pinning

### III. Config

**Implementation**: Environment variables via `.env`

```python
# src/config/settings.py
class Settings:
    def __init__(self):
        self.app_port = int(os.getenv("APP_PORT", "8501"))
        self.app_host = os.getenv("APP_HOST", "0.0.0.0")
```

**Benefits**:
- Environment-specific configuration
- No secrets in code
- Easy to change without rebuild

### IV. Backing Services

**Implementation**: Treat services as attached resources

```python
# Future: Database connection
db_url = os.getenv("DATABASE_URL")
db = connect(db_url)  # Attached resource
```

**Benefits**:
- Loose coupling
- Easy to swap services
- Environment-agnostic

### V. Build, Release, Run

**Implementation**: Separate scripts

```bash
./scripts/build.sh    # Build stage
./scripts/deploy.sh   # Release + Run stage
```

**Benefits**:
- Clear separation of concerns
- Rollback capability
- Reproducible deployments

### VI. Processes

**Implementation**: Stateless execution

```python
# No shared state between requests
# Each request is independent
def process_message(user_input: str) -> str:
    # Stateless processing
    return f"Hello World {user_input}"
```

**Benefits**:
- Horizontal scaling
- No session affinity needed
- Crash recovery

### VII. Port Binding

**Implementation**: Self-contained service

```python
# Streamlit binds to port
streamlit run src/app.py --server.port=8501
```

**Benefits**:
- No external web server needed
- Container-friendly
- Easy to scale

### VIII. Concurrency

**Implementation**: Process model

```bash
# Scale by running multiple instances
docker run -p 8501:8501 hello-world-app
docker run -p 8502:8501 hello-world-app
docker run -p 8503:8501 hello-world-app
```

**Benefits**:
- Horizontal scaling
- Load distribution
- High availability

### IX. Disposability

**Implementation**: Fast startup, graceful shutdown

```dockerfile
# Fast startup
CMD ["streamlit", "run", "src/app.py"]

# Graceful shutdown via signals
```

**Benefits**:
- Quick scaling
- Minimal downtime
- Robust deployment

### X. Dev/Prod Parity

**Implementation**: Same container everywhere

```bash
# Development
docker run hello-world-app:latest

# Production
docker run hello-world-app:latest
```

**Benefits**:
- Consistent behavior
- Fewer bugs
- Easier testing

### XI. Logs

**Implementation**: stdout/stderr streams

```python
import logging
logger = logging.getLogger(__name__)
logger.info("Processing message")  # To stdout
```

**Benefits**:
- Container-friendly
- Easy aggregation
- Standard practice

### XII. Admin Processes

**Implementation**: One-off scripts

```bash
# Run admin tasks
./scripts/test.sh      # Run tests
./scripts/build.sh     # Build container
```

**Benefits**:
- Consistent environment
- Repeatable tasks
- Version controlled

## Data Flow

### Request Flow

```
User Input
    ↓
Browser (HTTP POST)
    ↓
Streamlit Server
    ↓
app.py (Form Handler)
    ↓
MessageHandler.validate_input()
    ↓
MessageHandler.process_message()
    ↓
Return Result
    ↓
app.py (Display)
    ↓
Streamlit UI Update
    ↓
Browser (Render)
    ↓
User Sees Result
```

### Error Flow

```
User Input (Invalid)
    ↓
MessageHandler.validate_input()
    ↓
Returns False
    ↓
app.py (Error Handling)
    ↓
Display Error Message
    ↓
User Sees Error
```

## Technology Stack

### Core Technologies

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| Language | Python | 3.12 | Application logic |
| Framework | Streamlit | 1.31+ | Web UI |
| Package Manager | uv | Latest | Dependency management |
| Testing | pytest | 8.0+ | Test framework |
| Coverage | pytest-cov | 4.1+ | Code coverage |
| Linting | Ruff | 0.2+ | Code quality |
| Container | Docker | Latest | Containerization |
| Base Image | UBI 9 | Latest | Container base |

### Development Tools

- **Git**: Version control
- **Black**: Code formatting
- **VS Code**: IDE (recommended)
- **Docker Compose**: Multi-container orchestration

## Design Decisions

### Why Streamlit?

**Pros**:
- Rapid development
- Python-native
- Built-in UI components
- WebSocket support
- Easy deployment

**Cons**:
- Limited customization
- Single-page apps only
- Python-only

**Decision**: Chosen for simplicity and rapid prototyping

### Why UBI Base Image?

**Pros**:
- Enterprise-grade
- Security updates
- Red Hat support
- Minimal size
- Python 3.12 included

**Cons**:
- Larger than Alpine
- Red Hat ecosystem

**Decision**: Chosen for production readiness and security

### Why uv for Package Management?

**Pros**:
- Fast (Rust-based)
- Compatible with pip
- Modern tooling
- Better dependency resolution

**Cons**:
- Newer tool
- Less widespread adoption

**Decision**: Chosen for speed and modern features

## Security Architecture

### Container Security

1. **Non-root User**: Runs as UID 1001
2. **Minimal Base**: UBI with only required packages
3. **No Secrets in Image**: Environment variables only
4. **Health Checks**: Automated health monitoring

### Application Security

1. **Input Validation**: All inputs validated
2. **Length Limits**: Maximum message length enforced
3. **Error Handling**: No sensitive data in errors
4. **Logging**: Structured logging without secrets

### Network Security

1. **Port Binding**: Single port exposure (8501)
2. **HTTPS Ready**: Can run behind reverse proxy
3. **CORS**: Configurable if needed

## Scalability

### Horizontal Scaling

```bash
# Multiple instances
docker service create --replicas 3 hello-world-app

# Kubernetes
kubectl scale deployment hello-world-app --replicas=5
```

### Vertical Scaling

```bash
# Increase resources
docker run --memory="1g" --cpus="1.0" hello-world-app
```

### Load Balancing

- Nginx reverse proxy
- AWS ALB
- Kubernetes Ingress

### Performance Considerations

- **Stateless**: No session affinity needed
- **Fast Startup**: < 5 seconds
- **Low Memory**: ~256MB per instance
- **Efficient**: Minimal CPU usage

## Future Enhancements

1. **Database Integration**: Store message history
2. **Authentication**: User login system
3. **API Endpoint**: REST API for programmatic access
4. **Internationalization**: Multi-language support
5. **Analytics**: Usage tracking and metrics
6. **Rate Limiting**: Prevent abuse
7. **Caching**: Redis for performance
8. **Message Queue**: Async processing

---

**Architecture evolves with requirements! 🏗️**