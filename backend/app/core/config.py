"""
Application Configuration and Environment Settings.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    PROJECT_NAME: str = "Unified Public Health Surveillance System (UPHSS)"
    API_V1_STR: str = "/api"
    # Development-only defaults keep the hackathon demo runnable. Production
    # deployments must set these values through environment variables.
    ENVIRONMENT: str = "development"
    SECRET_KEY: str = "change-me-before-deployment"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 # 24 hours
    DEMO_ADMIN_EMAIL: str = "admin@uphss.gov"
    DEMO_ADMIN_PASSWORD: str = "admin123"
    
    # SQLite default database path
    DATABASE_URL: str = "sqlite:///./uphss_surveillance.db"
    
    # CORS Origins
    BACKEND_CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    MAX_UPLOAD_SIZE_BYTES: int = 15 * 1024 * 1024

settings = Settings()
