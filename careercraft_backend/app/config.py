from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # Database
    # Local MongoDB (uncomment if using local MongoDB)
    # MONGO_URI: str = "mongodb://localhost:27017"
    
    # MongoDB Atlas (cloud) - Read from .env file
    MONGO_URI: str = "mongodb://localhost:27017"  # Default fallback
    DATABASE_NAME: str = "careercraft"
    
    # JWT Settings
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "CareerCraft Backend"
    
    # File Upload Settings
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_FILE_TYPES: list = [".pdf", ".doc", ".docx"]
    
    # External API Keys (optional)
    OPENAI_API_KEY: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        env_file_encoding = "utf-8"

# Create settings instance
settings = Settings()
