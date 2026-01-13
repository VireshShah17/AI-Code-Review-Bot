from pydantic_settings import BaseSettings
from functools import lru_cache


# Configuration settings for the application
class Settings(BaseSettings):
    github_token: str = ""
    github_webhook_secret: str = ""
    anthropic_api_key: str = ""
    app_name: str = "AI Code Review Bot"

    # Configure to read from .env file
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False
    }


# Cached settings instance
@lru_cache()
def get_settings() -> Settings:
    return Settings()