import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base application configuration."""

    # Flask settings
    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() in ("true", "1", "yes")
    ENV = os.getenv("FLASK_ENV", "production")

    # Google Gemini API
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

    # Retry logic
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))
    RETRY_BASE_DELAY = int(os.getenv("RETRY_BASE_DELAY", 2))
