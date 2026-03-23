"""
Message handling business logic for the Hello World application.
Implements the core functionality of concatenating "Hello World" with user input.
"""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


class MessageHandler:
    """Handles message processing and validation."""

    GREETING = "Hello World"
    MAX_MESSAGE_LENGTH = 1000

    def __init__(self):
        """Initialize the MessageHandler."""
        logger.info("MessageHandler initialized")

    def process_message(self, user_input: Optional[str]) -> str:
        """
        Process user input and return greeting with message.

        Args:
            user_input: The user's input message

        Returns:
            Formatted greeting message

        Raises:
            ValueError: If input is None or exceeds maximum length
        """
        if user_input is None:
            logger.error("Received None as input")
            raise ValueError("Input cannot be None")

        # Validate message length
        if len(user_input) > self.MAX_MESSAGE_LENGTH:
            logger.warning(f"Input exceeds maximum length: {len(user_input)} characters")
            raise ValueError(
                f"Message too long. Maximum length is {self.MAX_MESSAGE_LENGTH} characters"
            )

        # Handle empty string
        if not user_input.strip():
            logger.info("Processing empty input")
            return self.GREETING

        # Process and return the message
        result = f"{self.GREETING} {user_input}"
        logger.info(f"Processed message: '{user_input}' -> '{result}'")
        return result

    def validate_input(self, user_input: Optional[str]) -> bool:
        """
        Validate user input without processing.

        Args:
            user_input: The user's input message

        Returns:
            True if input is valid, False otherwise
        """
        if user_input is None:
            return False

        if len(user_input) > self.MAX_MESSAGE_LENGTH:
            return False

        return True

    def get_greeting(self) -> str:
        """
        Get the base greeting message.

        Returns:
            The greeting string
        """
        return self.GREETING

# Made with Bob
