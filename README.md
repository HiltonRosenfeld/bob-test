# Hello World Application 👋

A simple, production-ready web application built with Python and Streamlit that demonstrates modern software engineering practices and 12-Factor App principles.

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.31+-red.svg)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code Coverage](https://img.shields.io/badge/coverage-≥85%25-brightgreen.svg)](docs/TESTING.md)

## 📋 Overview

This application provides a simple web interface where users can enter a message and receive a personalized "Hello World" greeting. Despite its simplicity, it showcases enterprise-grade architecture, comprehensive testing, containerization, and documentation.

**Example:**
- User Input: `from Python`
- System Output: `Hello World from Python`

## ✨ Features

- 🎨 **Modern UI**: Clean Streamlit interface
- 🔒 **Secure**: Non-root container execution, input validation
- 🧪 **Well-tested**: ≥85% code coverage with unit and integration tests
- 🐳 **Containerized**: UBI-based Docker image
- 📝 **Documented**: Comprehensive documentation for all use cases
- ⚙️ **Configurable**: Environment-based configuration
- 🏗️ **12-Factor App**: Follows industry best practices
- 🚀 **Production-ready**: Automated scripts for all operations

## 🚀 Quick Start

Get the application running in less than 5 minutes! (Tested on macOS and Linux)

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/hello-world-app.git
cd hello-world-app

# 2. Run setup (automatically uses Python 3.12)
./scripts/setup.sh

# 3. Start the application
./scripts/run.sh
```

The application will be available at `http://localhost:8501`

**Note**: Development and testing verified on macOS. Scripts are compatible with macOS and Linux.

For detailed instructions, see [QUICKSTART.md](docs/QUICKSTART.md)

## 📊 Architecture

### System Components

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
```

### User Flow

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit UI
    participant App as Application
    participant Handler as MessageHandler
    
    User->>UI: Enter message
    UI->>App: Submit
    App->>Handler: process_message()
    Handler->>Handler: Validate & concatenate
    Handler-->>App: Return result
    App->>UI: Display greeting
    UI-->>User: Show "Hello World [message]"
```

For detailed architecture, see [ARCHITECTURE.md](docs/ARCHITECTURE.md)

## 🛠️ Technology Stack

- **Language**: Python 3.12
- **Framework**: Streamlit 1.31+
- **Virtual Environment**: uv
- **Testing**: pytest with coverage
- **Container**: Docker with UBI 9
- **Automation**: Bash scripts
- **Architecture**: 12-Factor App principles

## 📦 Project Structure

```
hello-world-app/
├── src/                    # Application source code
│   ├── app.py             # Main Streamlit application
│   ├── core/              # Business logic
│   │   └── message_handler.py
│   └── config/            # Configuration management
│       └── settings.py
├── tests/                 # Test suite
│   ├── unit/              # Unit tests
│   └── integration/       # Integration tests
├── scripts/               # Automation scripts
│   ├── setup.sh          # Environment setup
│   ├── run.sh            # Run locally
│   ├── test.sh           # Run tests
│   ├── build.sh          # Build container
│   └── deploy.sh         # Deploy container
├── docs/                  # Documentation
├── Dockerfile            # Container definition
├── pyproject.toml        # Dependencies
└── README.md             # This file
```

## 🧪 Testing

Run the comprehensive test suite:

```bash
./scripts/test.sh
```

The test suite includes:
- **Unit tests**: Core business logic
- **Integration tests**: Full application flow
- **Coverage requirement**: ≥85%

For more details, see [TESTING.md](docs/TESTING.md)

## 🐳 Container Deployment

Build and deploy the containerized application:

```bash
# Build the container
./scripts/build.sh v1.0.0

# Deploy the container
./scripts/deploy.sh v1.0.0 8501
```

Access the application at `http://localhost:8501`

For more details, see [DEPLOYMENT.md](docs/DEPLOYMENT.md)

## 📚 Documentation

- **[QUICKSTART.md](docs/QUICKSTART.md)** - Get started in <5 minutes
- **[DEVELOPMENT.md](docs/DEVELOPMENT.md)** - Developer guide
- **[TESTING.md](docs/TESTING.md)** - Testing guide
- **[DEPLOYMENT.md](docs/DEPLOYMENT.md)** - Deployment guide
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - Technical architecture

## 🏗️ 12-Factor App Principles

This application implements all 12 factors:

| Factor | Implementation |
|--------|----------------|
| I. Codebase | Single Git repository |
| II. Dependencies | Explicit in pyproject.toml |
| III. Config | Environment variables |
| IV. Backing Services | Attached resources pattern |
| V. Build, Release, Run | Separate scripts |
| VI. Processes | Stateless execution |
| VII. Port Binding | Self-contained on 8501 |
| VIII. Concurrency | Horizontal scaling ready |
| IX. Disposability | Fast startup/shutdown |
| X. Dev/Prod Parity | Same container everywhere |
| XI. Logs | stdout/stderr streams |
| XII. Admin Processes | One-off scripts |

## 🤝 Contributing

Contributions are welcome! Please see [DEVELOPMENT.md](docs/DEVELOPMENT.md) for guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Containerized with [Red Hat UBI](https://www.redhat.com/en/blog/introducing-red-hat-universal-base-image)
- Follows [12-Factor App](https://12factor.net) methodology

## 📞 Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the documentation in the `docs/` directory
- Review the [QUICKSTART.md](docs/QUICKSTART.md) guide

---

**Made with ❤️ using Python and Streamlit**