from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = 'Interview Atlas API'
    environment: str = 'development'
    cors_origins: str = 'http://localhost:5173'
    gemini_api_key: str = ''
    firebase_project_id: str = ''
    firebase_service_account_json: str = ''
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

@lru_cache
def get_settings() -> Settings:
    return Settings()
