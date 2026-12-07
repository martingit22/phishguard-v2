"""
PhishGuard configuration management.
Loads settings from environment variables with safe defaults.
"""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = "PhishGuard"
    debug: bool = False
    log_level: str = "INFO"
    host: str = "0.0.0.0"
    port: int = 8000

    # Security / Upload limits
    max_upload_size_mb: int = 10
    allowed_extensions: str = ".eml,.txt"

    # Threat Intelligence (optional)
    virustotal_api_key: str = ""
    abuseipdb_api_key: str = ""

    # Rate limiting (requests per minute)
    vt_rate_limit: int = 4
    abuseipdb_rate_limit: int = 5

    @property
    def max_upload_bytes(self) -> int:
        return self.max_upload_size_mb * 1024 * 1024

    @property
    def allowed_extensions_list(self) -> list[str]:
        return [ext.strip().lower() for ext in self.allowed_extensions.split(",") if ext.strip()]

    @property
    def virustotal_enabled(self) -> bool:
        return bool(self.virustotal_api_key.strip())

    @property
    def abuseipdb_enabled(self) -> bool:
        return bool(self.abuseipdb_api_key.strip())


@lru_cache
def get_settings() -> Settings:
    """Cached settings instance."""
    return Settings()
