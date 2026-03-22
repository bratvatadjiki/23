from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    app_name: str = 'ProfDNK Backend'
    api_prefix: str = '/api/v1'
    secret_key: str = 'change-me'
    access_token_expire_minutes: int = 60 * 24
    algorithm: str = 'HS256'

    database_url_override: str | None = None

    postgres_user: str = 'postgres'
    postgres_password: str = 'postgres'
    postgres_db: str = 'profdnk'
    postgres_host: str = 'db'
    postgres_port: int = 5432

    cors_origins: list[str] = Field(default_factory=lambda: ['http://localhost:3000'])

    smtp_host: str = 'mailhog'
    smtp_port: int = 1025
    smtp_sender: str = 'noreply@profdnk.local'
    smtp_username: str | None = None
    smtp_password: str | None = None
    smtp_use_tls: bool = False
    smtp_use_ssl: bool = False

    public_base_url: str = 'http://localhost:3000'
    backend_base_url: str = 'http://localhost:8000'
    expiry_warning_days: int = 3
    worker_poll_interval_seconds: int = 5
    notifications_poll_interval_seconds: int = 300
    docx_storage_path: str = '/tmp/profdnk-artifacts'

    @property
    def database_url(self) -> str:
        if self.database_url_override:
            return self.database_url_override
        return (
            f'postgresql+psycopg://{self.postgres_user}:{self.postgres_password}'
            f'@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}'
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
