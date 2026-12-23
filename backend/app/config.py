from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"

class Settings(BaseSettings):
    app_name: str = "UCI Degree Graph"
    database_url: str = "postgresql+psycopg://postgres:postgres@db:5432/app"
    environment: str = "dev"
    anteater_api_base_url: str = "https://anteaterapi.com/v2/rest"
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

settings = Settings()