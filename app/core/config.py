# app\core\config.py
from pydantic_settings import BaseSettings          


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/url_db"
    REDIS_URL: str = "redis://localhost:6379/1"
    BASE_URL: str = "http://localhost:8001"
    SHORT_CODE_LENGTH: int = 6
    
    class Config:
        env_file = ".env"
        
settings = Settings()