# Modelo Supplier — Etapa 3

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text, func, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Supplier(Base):
    """Representa um fornecedor de produtos."""

    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(
    Integer,
    primary_key=True,
)

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    trade_name: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    document: Mapped[str | None] = mapped_column(
        String(18),
        unique=True,
        nullable=True,
        index=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    phone: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    address: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    # Relacionamento com produtos
    products: Mapped[list["Product"]] = relationship(
        back_populates="supplier",
        passive_deletes="all",
    )