# Development Guide 👨‍💻

Complete guide for developers working on the Hello World Application.

## Table of Contents

- [Getting Started](#getting-started)
- [Development Environment](#development-environment)
- [Code Structure](#code-structure)
- [Development Workflow](#development-workflow)
- [Code Style](#code-style)
- [Adding Features](#adding-features)
- [Debugging](#debugging)
- [Contributing](#contributing)

## Getting Started

### Prerequisites

- Python 3.12+
- Git
- uv (installed via setup script)
- Docker (optional)
- Code editor (VS Code recommended)

### Initial Setup

```bash
# Clone repository
git clone https://github.com/yourusername/hello-world-app.git
cd hello-world-app

# Run setup
./scripts/setup.sh

# Activate virtual environment
source .venv/bin/activate
```

## Development Environment

### Virtual Environment

The project uses `uv` for fast, reliable dependency management:

```bash
# Create virtual environment
uv venv

# Activate
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Install dependencies
uv pip install -e ".[dev]"
```

### IDE Setup

#### VS Code

Recommended extensions:
- Python
- Pylance
- Ruff
- GitLens

**Settings** (`.vscode/settings.json`):
```json
{
  "python.defaultInterpreterPath": ".venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "python.formatting.provider": "black",
  "editor.formatOnSave": true
}
```

## Code Structure

### Project Layout

```
src/
├── __init__.py
├── app.py                      # Main Streamlit application
├── core/
│   ├── __init__.py
│   └── message_handler.py      # Business logic
└── config/
    ├── __init__.py
    └── settings.py             # Configuration management
```

### Module Responsibilities

**`app.py`**
- Streamlit UI components
- User interaction handling
- Display logic
- Session state management

**`core/message_handler.py`**
- Business logic
- Message processing
- Input validation
- Core functionality

**`config/settings.py`**
- Environment variable loading
- Configuration management
- Settings validation

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### 2. Make Changes

Edit code following the [Code Style](#code-style) guidelines.

### 3. Run Tests

```bash
./scripts/test.sh
```

### 4. Format Code

```bash
# Format with black
black src/ tests/

# Lint with ruff
ruff check src/ tests/
```

### 5. Commit Changes

```bash
git add .
git commit -m "feat: add new feature"
```

### 6. Push and Create PR

```bash
git push origin feature/your-feature-name
```

## Code Style

### Python Style Guide

Follow PEP 8 with these specifics:

- **Line length**: 100 characters
- **Indentation**: 4 spaces
- **Quotes**: Double quotes for strings
- **Imports**: Organized (stdlib, third-party, local)

### Formatting Tools

**Black** (code formatter):
```bash
black src/ tests/
```

**Ruff** (linter):
```bash
ruff check src/ tests/
ruff check --fix src/ tests/  # Auto-fix
```

### Naming Conventions

```python
# Classes: PascalCase
class MessageHandler:
    pass

# Functions/methods: snake_case
def process_message(input_text):
    pass

# Constants: UPPER_SNAKE_CASE
MAX_MESSAGE_LENGTH = 1000

# Private: _leading_underscore
def _internal_helper():
    pass
```

### Documentation

**Docstrings** (Google style):
```python
def process_message(user_input: str) -> str:
    """
    Process user input and return greeting.

    Args:
        user_input: The user's input message

    Returns:
        Formatted greeting message

    Raises:
        ValueError: If input is None or too long
    """
    pass
```

## Adding Features

### Example: Add Custom Greeting

**1. Update MessageHandler**

```python
# src/core/message_handler.py
class MessageHandler:
    def __init__(self, custom_greeting: str = "Hello World"):
        self.greeting = custom_greeting
    
    def process_message(self, user_input: str) -> str:
        if not user_input.strip():
            return self.greeting
        return f"{self.greeting} {user_input}"
```

**2. Add Tests**

```python
# tests/unit/test_message_handler.py
def test_custom_greeting():
    handler = MessageHandler(custom_greeting="Hi")
    result = handler.process_message("there")
    assert result == "Hi there"
```

**3. Update UI**

```python
# src/app.py
custom_greeting = st.text_input("Custom Greeting", value="Hello World")
handler = MessageHandler(custom_greeting=custom_greeting)
```

**4. Run Tests**

```bash
./scripts/test.sh
```

**5. Update Documentation**

Update relevant docs in `docs/` directory.

## Debugging

### Local Debugging

**Print Debugging**:
```python
import logging
logger = logging.getLogger(__name__)
logger.info(f"Processing: {user_input}")
```

**Streamlit Debugging**:
```python
st.write("Debug:", variable)
st.json(data_dict)
```

**Python Debugger**:
```python
import pdb; pdb.set_trace()
```

### VS Code Debugging

**Launch configuration** (`.vscode/launch.json`):
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: Streamlit",
      "type": "python",
      "request": "launch",
      "module": "streamlit",
      "args": ["run", "src/app.py"],
      "console": "integratedTerminal"
    }
  ]
}
```

### Container Debugging

```bash
# Run container with shell
docker run -it --entrypoint /bin/bash hello-world-app:latest

# View logs
docker logs hello-world-app

# Follow logs
docker logs -f hello-world-app

# Execute command in running container
docker exec -it hello-world-app bash
```

## Testing During Development

### Watch Mode

```bash
# Install pytest-watch
pip install pytest-watch

# Run tests on file changes
ptw tests/
```

### Quick Test Cycle

```bash
# Run specific test
pytest tests/unit/test_message_handler.py::test_name -v

# Run tests matching pattern
pytest tests/ -k "message" -v

# Run last failed tests
pytest tests/ --lf
```

## Environment Variables

### Development `.env`

```bash
APP_PORT=8501
APP_HOST=0.0.0.0
APP_TITLE=Hello World Application (Dev)
LOG_LEVEL=DEBUG
ENVIRONMENT=development
```

### Loading Environment

```python
from src.config.settings import settings

print(settings.app_port)  # 8501
print(settings.environment)  # development
```

## Common Development Tasks

### Add New Dependency

```bash
# Add to pyproject.toml
[project]
dependencies = [
    "streamlit>=1.31.0",
    "new-package>=1.0.0",  # Add here
]

# Install
uv pip install -e ".[dev]"
```

### Update Dependencies

```bash
# Update all
uv pip install --upgrade -e ".[dev]"

# Update specific package
uv pip install --upgrade streamlit
```

### Run Linting

```bash
# Check code
ruff check src/ tests/

# Auto-fix issues
ruff check --fix src/ tests/

# Format code
black src/ tests/
```

### Generate Coverage Report

```bash
pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html
```

## Git Workflow

### Commit Message Format

Follow Conventional Commits:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Adding tests
- `chore`: Maintenance

**Examples:**
```bash
git commit -m "feat(handler): add custom greeting support"
git commit -m "fix(app): handle empty input correctly"
git commit -m "docs(readme): update installation steps"
```

### Branch Naming

```
feature/description
bugfix/description
hotfix/description
docs/description
```

## Contributing

### Pull Request Process

1. **Fork** the repository
2. **Create** feature branch
3. **Make** changes
4. **Add** tests
5. **Update** documentation
6. **Run** tests and linting
7. **Commit** with conventional commits
8. **Push** to your fork
9. **Create** pull request

### PR Checklist

- [ ] Tests pass (`./scripts/test.sh`)
- [ ] Coverage ≥85%
- [ ] Code formatted (`black src/ tests/`)
- [ ] Linting passes (`ruff check src/ tests/`)
- [ ] Documentation updated
- [ ] Commit messages follow convention
- [ ] PR description is clear

## Troubleshooting

### Issue: Import errors

```bash
# Ensure virtual environment is activated
source .venv/bin/activate

# Reinstall dependencies
uv pip install -e ".[dev]"
```

### Issue: Tests fail

```bash
# Clean and reinstall
rm -rf .venv
./scripts/setup.sh
./scripts/test.sh
```

### Issue: Streamlit not updating

```bash
# Clear Streamlit cache
streamlit cache clear
```

## Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Python Style Guide (PEP 8)](https://pep8.org)
- [12-Factor App](https://12factor.net)
- [Conventional Commits](https://www.conventionalcommits.org)

---

**Happy coding! 🚀**