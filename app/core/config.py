from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str

    cors_origin: list[str] = ["http://localhost:5173"]

settings = Settings()
