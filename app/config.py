from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env")
    
    app_name: str = "TaskManager API"
    app_version: str = "1.0.0"
    database_url: str = "postgresql://taskmanager:taskmanager@db:5432/taskmanager"


settings = Settings()
