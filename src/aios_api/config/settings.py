from functools import lru_cache

from pydantic import AliasChoices, Field, PostgresDsn, RedisDsn, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuração central; valores via env com prefixo API_ (exceto overrides)."""

    model_config = SettingsConfigDict(
        env_prefix="API_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AI Enterprise Hub API"
    debug: bool = False
    api_v1_prefix: str = "/api/v1"

    database_url: PostgresDsn = Field(
        default="postgresql+asyncpg://aios:aios_dev_change_me@localhost:5432/aios",
        validation_alias=AliasChoices("API_DATABASE_URL", "DATABASE_URL"),
    )
    redis_url: RedisDsn = Field(
        default="redis://localhost:6379/0",
        validation_alias=AliasChoices("API_REDIS_URL", "REDIS_URL"),
    )

    jwt_secret: str = Field(
        default="change_me",
        validation_alias=AliasChoices("API_JWT_SECRET", "JWT_SECRET"),
    )
    jwt_issuer: str = Field(
        default="aios-api",
        validation_alias=AliasChoices("API_JWT_ISSUER", "JWT_ISSUER"),
    )
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 14

    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:3000"],
        validation_alias=AliasChoices("API_CORS_ORIGINS", "CORS_ORIGINS"),
    )

    otel_exporter_otlp_endpoint: str | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "OTEL_EXPORTER_OTLP_ENDPOINT",
            "API_OTEL_EXPORTER_OTLP_ENDPOINT",
        ),
    )
    otel_service_name: str = Field(
        default="aios-api",
        validation_alias=AliasChoices("OTEL_SERVICE_NAME", "API_OTEL_SERVICE_NAME"),
    )

    qdrant_url: str = Field(
        default="http://localhost:6333",
        validation_alias=AliasChoices("API_QDRANT_URL", "QDRANT_URL"),
    )
    qdrant_api_key: str | None = Field(
        default=None,
        validation_alias=AliasChoices("API_QDRANT_API_KEY", "QDRANT_API_KEY"),
    )

    s3_endpoint_url: str | None = Field(
        default=None,
        validation_alias=AliasChoices("API_S3_ENDPOINT_URL", "S3_ENDPOINT_URL"),
    )
    s3_access_key: str | None = Field(
        default=None,
        validation_alias=AliasChoices("API_S3_ACCESS_KEY", "S3_ACCESS_KEY"),
    )
    s3_secret_key: str | None = Field(
        default=None,
        validation_alias=AliasChoices("API_S3_SECRET_KEY", "S3_SECRET_KEY"),
    )
    s3_bucket: str = Field(
        default="aios-artifacts",
        validation_alias=AliasChoices("API_S3_BUCKET", "S3_BUCKET"),
    )
    s3_region: str = Field(
        default="us-east-1",
        validation_alias=AliasChoices("API_S3_REGION", "S3_REGION"),
    )

    @field_validator("cors_origins", mode="before")
    @classmethod
    def split_origins(cls, v: str | list[str]) -> list[str]:
        if isinstance(v, str):
            return [s.strip() for s in v.split(",") if s.strip()]
        return v


@lru_cache
def get_settings() -> Settings:
    return Settings()
