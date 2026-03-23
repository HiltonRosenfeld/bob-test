"""
Unit tests for MessageHandler class.
Tests core business logic and edge cases.
"""

import pytest
from src.core.message_handler import MessageHandler


class TestMessageHandler:
    """Test suite for MessageHandler class."""

    @pytest.fixture
    def handler(self):
        """Create a MessageHandler instance for testing."""
        return MessageHandler()

    def test_initialization(self, handler):
        """Test MessageHandler initialization."""
        assert handler is not None
        assert handler.GREETING == "Hello World"
        assert handler.MAX_MESSAGE_LENGTH == 1000

    def test_process_message_with_valid_input(self, handler):
        """Test processing a valid message."""
        result = handler.process_message("from Python")
        assert result == "Hello World from Python"

    def test_process_message_with_empty_string(self, handler):
        """Test processing an empty string."""
        result = handler.process_message("")
        assert result == "Hello World"

    def test_process_message_with_whitespace_only(self, handler):
        """Test processing whitespace-only input."""
        result = handler.process_message("   ")
        assert result == "Hello World"

    def test_process_message_with_none_raises_error(self, handler):
        """Test that None input raises ValueError."""
        with pytest.raises(ValueError, match="Input cannot be None"):
            handler.process_message(None)

    def test_process_message_with_special_characters(self, handler):
        """Test processing message with special characters."""
        result = handler.process_message("!@#$%^&*()")
        assert result == "Hello World !@#$%^&*()"

    def test_process_message_with_unicode(self, handler):
        """Test processing message with unicode characters."""
        result = handler.process_message("世界 🌍")
        assert result == "Hello World 世界 🌍"

    def test_process_message_with_newlines(self, handler):
        """Test processing message with newlines."""
        result = handler.process_message("line1\nline2")
        assert result == "Hello World line1\nline2"

    def test_process_message_with_max_length(self, handler):
        """Test processing message at maximum length."""
        max_message = "a" * handler.MAX_MESSAGE_LENGTH
        result = handler.process_message(max_message)
        assert result == f"Hello World {max_message}"

    def test_process_message_exceeds_max_length(self, handler):
        """Test that message exceeding max length raises ValueError."""
        too_long = "a" * (handler.MAX_MESSAGE_LENGTH + 1)
        with pytest.raises(ValueError, match="Message too long"):
            handler.process_message(too_long)

    def test_process_message_with_leading_trailing_spaces(self, handler):
        """Test processing message with leading/trailing spaces."""
        result = handler.process_message("  test  ")
        assert result == "Hello World   test  "

    def test_validate_input_with_valid_string(self, handler):
        """Test validation with valid input."""
        assert handler.validate_input("valid message") is True

    def test_validate_input_with_empty_string(self, handler):
        """Test validation with empty string."""
        assert handler.validate_input("") is True

    def test_validate_input_with_none(self, handler):
        """Test validation with None."""
        assert handler.validate_input(None) is False

    def test_validate_input_with_max_length(self, handler):
        """Test validation at maximum length."""
        max_message = "a" * handler.MAX_MESSAGE_LENGTH
        assert handler.validate_input(max_message) is True

    def test_validate_input_exceeds_max_length(self, handler):
        """Test validation with message exceeding max length."""
        too_long = "a" * (handler.MAX_MESSAGE_LENGTH + 1)
        assert handler.validate_input(too_long) is False

    def test_get_greeting(self, handler):
        """Test getting the base greeting."""
        assert handler.get_greeting() == "Hello World"

    def test_multiple_messages_same_handler(self, handler):
        """Test processing multiple messages with same handler instance."""
        result1 = handler.process_message("first")
        result2 = handler.process_message("second")
        result3 = handler.process_message("third")

        assert result1 == "Hello World first"
        assert result2 == "Hello World second"
        assert result3 == "Hello World third"

    def test_process_message_with_numbers(self, handler):
        """Test processing message with numbers."""
        result = handler.process_message("123456")
        assert result == "Hello World 123456"

    def test_process_message_with_mixed_content(self, handler):
        """Test processing message with mixed content."""
        result = handler.process_message("Test 123 !@# ABC")
        assert result == "Hello World Test 123 !@# ABC"

    @pytest.mark.parametrize(
        "input_message,expected_output",
        [
            ("Python", "Hello World Python"),
            ("", "Hello World"),
            ("123", "Hello World 123"),
            ("test message", "Hello World test message"),
            ("UPPERCASE", "Hello World UPPERCASE"),
        ],
    )
    def test_process_message_parametrized(self, handler, input_message, expected_output):
        """Parametrized test for various input messages."""
        result = handler.process_message(input_message)
        assert result == expected_output

# Made with Bob
