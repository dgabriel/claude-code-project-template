from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration, sourced from env vars (or backend/.env locally).

    Every new setting added here must also be documented (key only, no value)
    in the repo-root .env.example so the configuration contract stays visible.
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Default matches docker-compose.yml so a fresh clone works with zero config.
    # Kept multi-line (trailing comma) so slug renames can't overflow the line limit.
    database_url: str = Field(
        default="postgresql+asyncpg://myapp:myapp@127.0.0.1:5432/myapp",
    )
    secret_key: str = Field(default="")
    allowed_origins: str = Field(default="")
    environment: Literal["development", "staging", "production"] = "development"
    # Public base URL of the frontend, used to build absolute links.
    app_base_url: str = Field(default="http://127.0.0.1:5173")
    # Public base URL of the API itself; falls back to app_base_url when unset
    # (same-host deployments that proxy /api).
    api_base_url: str = Field(default="")

    # ----------------------------------------------------------------------- #
    # Feature flags
    #
    # App-level toggles, flipped per-environment via env vars (no redeploy).
    # Conventions: name the boolean flag clearly, default it OFF (safe in prod),
    # keep any companion config beside it, and document every flag in
    # docs/feature-flags.md (+ .env.example). Add new flags below this banner.
    # ----------------------------------------------------------------------- #

    @field_validator("database_url")
    @classmethod
    def _normalize_async_driver(cls, value: str) -> str:
        # Managed Postgres providers often emit a bare postgresql:// (or
        # postgres://) URL, but the app and alembic use async engines that
        # require the +asyncpg driver. Prefix swap only; the rest
        # (userinfo/host/port/path/query) is preserved verbatim.
        if value.startswith("postgresql+"):
            return value
        if value.startswith("postgresql://"):
            return "postgresql+asyncpg://" + value[len("postgresql://") :]
        if value.startswith("postgres://"):
            return "postgresql+asyncpg://" + value[len("postgres://") :]
        return value

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
