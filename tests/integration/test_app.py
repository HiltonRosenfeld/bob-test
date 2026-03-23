"""
Integration tests for the Streamlit application.
Tests the full application flow and UI components.
"""

import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.core.message_handler import MessageHandler
from src.config.settings import settings


class TestAppIntegration:
    """Integration tests for the Streamlit application."""

    def test_message_handler_initialization(self):
        """Test that MessageHandler can be initialized."""
        handler = MessageHandler()
        assert handler is not None
        assert handler.GREETING == "Hello World"

    def test_settings_loaded(self):
        """Test that settings are loaded correctly."""
        assert settings is not None
        assert settings.app_title is not None
        assert settings.app_port > 0
        assert settings.app_host is not None

    def test_settings_default_values(self):
        """Test that settings have sensible defaults."""
        assert settings.app_port == 8501 or isinstance(settings.app_port, int)
        assert settings.app_host in ["0.0.0.0", "localhost", "127.0.0.1"]
        assert settings.log_level in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

    def test_end_to_end_message_processing(self):
        """Test end-to-end message processing flow."""
        handler = MessageHandler()
        
        # Test valid input
        result = handler.process_message("integration test")
        assert result == "Hello World integration test"
        
        # Test empty input
        result = handler.process_message("")
        assert result == "Hello World"

    def test_error_handling_flow(self):
        """Test error handling in the application flow."""
        handler = MessageHandler()
        
        # Test None input
        with pytest.raises(ValueError):
            handler.process_message(None)
        
        # Test too long input
        with pytest.raises(ValueError):
            handler.process_message("a" * 1001)

    def test_validation_flow(self):
        """Test validation flow before processing."""
        handler = MessageHandler()
        
        # Valid inputs
        assert handler.validate_input("test") is True
        assert handler.validate_input("") is True
        
        # Invalid inputs
        assert handler.validate_input(None) is False
        assert handler.validate_input("a" * 1001) is False

    def test_configuration_environment_integration(self):
        """Test that configuration integrates with environment."""
        # Test environment methods
        assert isinstance(settings.is_development(), bool)
        assert isinstance(settings.is_production(), bool)
        
        # Only one should be true (or both false for other environments)
        if settings.environment.lower() in ["development", "production"]:
            assert settings.is_development() != settings.is_production()

    def test_message_handler_with_settings(self):
        """Test MessageHandler works with application settings."""
        handler = MessageHandler()
        
        # Verify max length from handler matches expectations
        assert handler.MAX_MESSAGE_LENGTH == 1000
        
        # Test processing with various lengths
        short_msg = "a" * 10
        medium_msg = "a" * 500
        max_msg = "a" * handler.MAX_MESSAGE_LENGTH
        
        assert handler.process_message(short_msg) == f"Hello World {short_msg}"
        assert handler.process_message(medium_msg) == f"Hello World {medium_msg}"
        assert handler.process_message(max_msg) == f"Hello World {max_msg}"

    def test_multiple_handlers_independence(self):
        """Test that multiple handler instances work independently."""
        handler1 = MessageHandler()
        handler2 = MessageHandler()
        
        result1 = handler1.process_message("first")
        result2 = handler2.process_message("second")
        
        assert result1 == "Hello World first"
        assert result2 == "Hello World second"

    def test_settings_repr(self):
        """Test settings string representation."""
        settings_str = repr(settings)
        assert "Settings" in settings_str
        assert "app_port" in settings_str
        assert "app_host" in settings_str

    @pytest.mark.parametrize(
        "test_input,expected_valid",
        [
            ("valid message", True),
            ("", True),
            ("a" * 1000, True),
            (None, False),
            ("a" * 1001, False),
        ],
    )
    def test_validation_integration(self, test_input, expected_valid):
        """Parametrized integration test for validation."""
        handler = MessageHandler()
        assert handler.validate_input(test_input) == expected_valid

    def test_logging_configuration(self):
        """Test that logging is properly configured."""
        import logging
        
        # Verify log level is set
        log_level = getattr(logging, settings.log_level, None)
        assert log_level is not None
        assert isinstance(log_level, int)

    def test_app_imports(self):
        """Test that all required modules can be imported."""
        try:
            from src.core.message_handler import MessageHandler
            from src.config.settings import settings
            assert True
        except ImportError as e:
            pytest.fail(f"Failed to import required modules: {e}")

    def test_greeting_consistency(self):
        """Test that greeting is consistent across the application."""
        handler = MessageHandler()
        greeting = handler.get_greeting()
        
        # Test that greeting is used consistently
        result = handler.process_message("test")
        assert result.startswith(greeting)

    def test_concurrent_message_processing(self):
        """Test processing multiple messages in sequence."""
        handler = MessageHandler()
        messages = ["first", "second", "third", "fourth", "fifth"]
        
        results = [handler.process_message(msg) for msg in messages]
        
        for i, msg in enumerate(messages):
            assert results[i] == f"Hello World {msg}"

    def test_special_characters_integration(self):
        """Test integration with various special characters."""
        handler = MessageHandler()
        special_inputs = [
            "!@#$%",
            "test\nwith\nnewlines",
            "tabs\there",
            "unicode: 你好",
            "emoji: 😀🎉",
        ]
        
        for input_msg in special_inputs:
            result = handler.process_message(input_msg)
            assert result == f"Hello World {input_msg}"
            assert handler.validate_input(input_msg) is True

# Made with Bob
