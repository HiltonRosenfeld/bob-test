"""
Configuration management for the Hello World application.
Implements 12-Factor App principle: Config stored in environment.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""

    def __init__(self):
        """Initialize settings from environment variables."""
        self.app_port: int = int(os.getenv("APP_PORT", "8501"))
        self.app_host: str = os.getenv("APP_HOST", "0.0.0.0")
        self.app_title: str = os.getenv("APP_TITLE", "Hello World Application")
        self.log_level: str = os.getenv("LOG_LEVEL", "INFO")
        self.environment: str = os.getenv("ENVIRONMENT", "development")

    def __repr__(self) -> str:
        """String representation of settings."""
        return (
            f"Settings(app_port={self.app_port}, app_host={self.app_host}, "
            f"app_title={self.app_title}, log_level={self.log_level}, "
            f"environment={self.environment})"
        )

    def is_production(self) -> bool:
        """Check if running in production environment."""
        return self.environment.lower() == "production"

    def is_development(self) -> bool:
        """Check if running in development environment."""
        return self.environment.lower() == "development"


# Global settings instance
settings = Settings()

# Made with Bob
