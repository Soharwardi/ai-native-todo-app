from pydantic_settings import SettingsConfigDict, BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

    # Database settings
    database_url: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/todo_app")
    db_echo: bool = os.getenv("DB_ECHO", "False").lower() == "true"
    
    # JWT settings
    secret_key: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    algorithm: str = os.getenv("ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))  # 24 hours
    
    # Application settings
    app_name: str = os.getenv("APP_NAME", "Todo API")
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    api_prefix: str = os.getenv("API_PREFIX", "/api")


settings = Settings()