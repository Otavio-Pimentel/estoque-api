"""
Base declarativa do SQLAlchemy, compartilhada por todos os modelos.

Todos os arquivos em app/models/ importarão daqui.
Será implementado na Etapa 3 — Banco de Dados.
"""


from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe-base para todos os modelos do banco de dados."""

    pass
