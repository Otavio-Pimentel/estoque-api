"""
Configurações centrais da aplicação.

Lê variáveis de ambiente usando Pydantic Settings.
Será implementado na Etapa 3 — Banco de Dados.
"""


from functools import lru_cache
from urllib.parse import quote_plus

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações centralizadas da aplicação."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Aplicação
    app_env: str = "development"
    app_debug: bool = False
    app_secret_key: SecretStr

    # PostgreSQL
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str
    postgres_user: str
    postgres_password: SecretStr

    # JWT
    jwt_secret_key: SecretStr
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30

    # Administrador inicial
    admin_username: str
    admin_email: str
    admin_password: SecretStr

    # CORS
    allowed_origins: str = "http://localhost:5173"

    @property
    def database_url(self) -> str:
        """Monta a URL de conexão com PostgreSQL."""

        user = quote_plus(self.postgres_user)
        password = quote_plus(self.postgres_password.get_secret_value())

        return (
            f"postgresql+psycopg2://{user}:{password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def cors_origins(self) -> list[str]:
        """Converte as origens CORS em uma lista."""

        return [
            origin.strip()
            for origin in self.allowed_origins.split(",")
            if origin.strip()
        ]


@lru_cache
def get_settings() -> Settings:
    """Retorna uma instância reutilizável das configurações."""

    return Settings()
