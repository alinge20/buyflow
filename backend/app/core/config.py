from functools import lru_cache
from pydantic import AnyUrl, model_validator
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    app_name: str = "BuyFlow API"
    environment: str = "development"
    # Solo para desarrollo local. En producción debe venir desde el entorno.
    secret_key: str = "dev-only-change-me"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    database_url: AnyUrl = "sqlite:///./dev.db"
    redis_url: str = "redis://redis:6379/0"

    cors_origins: List[str] = ["*"]

    rate_limit_requests: int = 100
    rate_limit_window_seconds: int = 60

    opentelemetry_endpoint: str | None = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @model_validator(mode="after")
    def require_safe_production_settings(self):
        if self.environment.lower() == "production":
            if self.secret_key in {"change-me", "dev-only-change-me", "dev-secret-change-me"}:
                raise ValueError("SECRET_KEY debe configurarse con un valor seguro en producción")
            if "*" in self.cors_origins:
                raise ValueError("CORS_ORIGINS no puede permitir cualquier origen en producción")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
