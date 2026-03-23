# Testing Guide 🧪

Comprehensive guide for testing the Hello World Application.

## Overview

The application includes a robust test suite with:
- **Unit tests**: Testing individual components
- **Integration tests**: Testing component interactions
- **Coverage requirement**: ≥85% code coverage
- **Automated execution**: Via scripts and CI/CD

## Test Structure

```
tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   └── test_message_handler.py    # Unit tests for business logic
└── integration/
    ├── __init__.py
    └── test_app.py                 # Integration tests for full app
```

## Running Tests

### Quick Test Run

```bash
./scripts/test.sh
```

This script will:
1. Activate the virtual environment
2. Run all tests with pytest
3. Generate coverage reports (HTML and XML)
4. Verify ≥85% coverage requirement
5. Display results

### Manual Test Execution

```bash
# Activate virtual environment
source .venv/bin/activate

# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src --cov-report=html --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_message_handler.py

# Run specific test
pytest tests/unit/test_message_handler.py::TestMessageHandler::test_process_message_with_valid_input

# Run with verbose output
pytest tests/ -v

# Run with extra verbose output
pytest tests/ -vv
```

## Test Categories

### Unit Tests

Located in `tests/unit/test_message_handler.py`

**Purpose**: Test the `MessageHandler` class in isolation

**Test Cases:**

| Test | Description | Expected Result |
|------|-------------|-----------------|
| `test_initialization` | Handler initialization | Handler created successfully |
| `test_process_message_with_valid_input` | Valid message processing | Correct concatenation |
| `test_process_message_with_empty_string` | Empty string handling | Returns base greeting |
| `test_process_message_with_whitespace_only` | Whitespace handling | Returns base greeting |
| `test_process_message_with_none_raises_error` | None input | Raises ValueError |
| `test_process_message_with_special_characters` | Special chars | Handles correctly |
| `test_process_message_with_unicode` | Unicode support | Handles correctly |
| `test_process_message_with_newlines` | Newline handling | Preserves newlines |
| `test_process_message_with_max_length` | Max length input | Processes successfully |
| `test_process_message_exceeds_max_length` | Over max length | Raises ValueError |
| `test_validate_input_*` | Input validation | Correct validation |
| `test_get_greeting` | Get base greeting | Returns "Hello World" |

**Run unit tests only:**
```bash
pytest tests/unit/ -v
```

### Integration Tests

Located in `tests/integration/test_app.py`

**Purpose**: Test the full application flow and component interactions

**Test Cases:**

| Test | Description | Expected Result |
|------|-------------|-----------------|
| `test_message_handler_initialization` | Handler creation | Successful initialization |
| `test_settings_loaded` | Configuration loading | Settings loaded correctly |
| `test_end_to_end_message_processing` | Full message flow | Complete processing |
| `test_error_handling_flow` | Error scenarios | Proper error handling |
| `test_validation_flow` | Validation logic | Correct validation |
| `test_configuration_environment_integration` | Config integration | Environment works |
| `test_multiple_handlers_independence` | Handler isolation | Independent operation |

**Run integration tests only:**
```bash
pytest tests/integration/ -v
```

## Coverage Reports

### Viewing Coverage

After running tests, coverage reports are generated:

**HTML Report** (recommended):
```bash
open htmlcov/index.html
```

**Terminal Report**:
```bash
pytest tests/ --cov=src --cov-report=term-missing
```

**XML Report** (for CI/CD):
```bash
# Generated automatically at coverage.xml
```

### Coverage Requirements

- **Minimum**: 85%
- **Target**: 90%+
- **Exclusions**: 
  - `__init__.py` files
  - Test files themselves
  - Type checking blocks

### Coverage Configuration

Defined in `pyproject.toml`:

```toml
[tool.coverage.run]
source = ["src"]
omit = [
    "*/tests/*",
    "*/__init__.py",
]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if __name__ == .__main__.:",
    "if TYPE_CHECKING:",
]
```

## Writing New Tests

### Unit Test Template

```python
import pytest
from src.core.message_handler import MessageHandler

class TestNewFeature:
    """Test suite for new feature."""

    @pytest.fixture
    def handler(self):
        """Create a MessageHandler instance for testing."""
        return MessageHandler()

    def test_new_functionality(self, handler):
        """Test description."""
        # Arrange
        input_data = "test input"
        
        # Act
        result = handler.process_message(input_data)
        
        # Assert
        assert result == "Hello World test input"
```

### Integration Test Template

```python
import pytest
from src.core.message_handler import MessageHandler
from src.config.settings import settings

class TestNewIntegration:
    """Integration test for new feature."""

    def test_feature_integration(self):
        """Test feature integration."""
        # Arrange
        handler = MessageHandler()
        
        # Act
        result = handler.process_message("integration")
        
        # Assert
        assert result == "Hello World integration"
        assert settings is not None
```

### Parametrized Tests

For testing multiple scenarios:

```python
@pytest.mark.parametrize(
    "input_message,expected_output",
    [
        ("test1", "Hello World test1"),
        ("test2", "Hello World test2"),
        ("", "Hello World"),
    ],
)
def test_multiple_scenarios(handler, input_message, expected_output):
    """Test multiple input scenarios."""
    result = handler.process_message(input_message)
    assert result == expected_output
```

## Test Best Practices

### 1. Test Naming

- Use descriptive names: `test_process_message_with_empty_string`
- Follow pattern: `test_<what>_<condition>_<expected>`

### 2. Test Structure

Use the Arrange-Act-Assert pattern:

```python
def test_example(self):
    # Arrange: Set up test data
    handler = MessageHandler()
    input_data = "test"
    
    # Act: Execute the code being tested
    result = handler.process_message(input_data)
    
    # Assert: Verify the result
    assert result == "Hello World test"
```

### 3. Test Independence

- Each test should be independent
- Don't rely on test execution order
- Use fixtures for setup/teardown

### 4. Test Coverage

- Test happy paths
- Test edge cases
- Test error conditions
- Test boundary values

## Continuous Integration

### GitHub Actions

Tests run automatically on:
- Every push to main branch
- Every pull request
- Manual workflow dispatch

**Workflow file**: `.github/workflows/ci.yml`

### CI Test Execution

```yaml
- name: Run tests
  run: |
    source .venv/bin/activate
    pytest tests/ --cov=src --cov-report=xml --cov-fail-under=85
```

## Debugging Tests

### Run with Debug Output

```bash
pytest tests/ -vv --tb=long
```

### Run Specific Test with Print Statements

```bash
pytest tests/unit/test_message_handler.py::test_name -s
```

### Use pytest debugger

```python
def test_example():
    import pdb; pdb.set_trace()
    # Test code here
```

## Performance Testing

### Measure Test Execution Time

```bash
pytest tests/ --durations=10
```

### Profile Tests

```bash
pytest tests/ --profile
```

## Test Maintenance

### Regular Tasks

1. **Update tests** when adding features
2. **Review coverage** after changes
3. **Remove obsolete tests** when refactoring
4. **Keep tests fast** (< 1 second per test)

### Coverage Goals

- **New code**: 100% coverage
- **Modified code**: Maintain or improve coverage
- **Overall**: Keep ≥85%

## Troubleshooting

### Issue: Tests fail locally but pass in CI

**Solution**: Ensure environment consistency
```bash
./scripts/setup.sh  # Recreate environment
./scripts/test.sh   # Run tests
```

### Issue: Coverage below 85%

**Solution**: Identify uncovered code
```bash
pytest tests/ --cov=src --cov-report=term-missing
# Look for lines marked with "!"
```

### Issue: Import errors in tests

**Solution**: Check Python path
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
pytest tests/
```

### Issue: Slow tests

**Solution**: Use pytest-xdist for parallel execution
```bash
pip install pytest-xdist
pytest tests/ -n auto
```

## Quick Reference

### Essential Commands

```bash
# Run all tests
./scripts/test.sh

# Run specific test file
pytest tests/unit/test_message_handler.py

# Run with coverage
pytest tests/ --cov=src

# View coverage report
open htmlcov/index.html

# Run tests in watch mode
pytest-watch tests/
```

### Pytest Options

```bash
-v          # Verbose output
-vv         # Extra verbose
-s          # Show print statements
-x          # Stop on first failure
-k PATTERN  # Run tests matching pattern
--lf        # Run last failed tests
--ff        # Run failed tests first
```

---

**Remember**: Good tests are the foundation of reliable software! 🧪