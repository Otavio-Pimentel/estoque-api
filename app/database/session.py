"""
Configuração da sessão com o banco de dados.

Cria a engine SQLAlchemy e a fábrica de sessões.
Será implementado na Etapa 3 — Banco de Dados.
"""


from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings


settings = get_settings()

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    echo=settings.app_debug,
)

SessionLocal = sessionmaker(
    bind=engine,
    class_=Session,
    autoflush=False,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    """Disponibiliza uma sessão do banco e garante seu fechamento."""

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
