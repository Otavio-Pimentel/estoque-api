# Modelo Product — Etapa 3


from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Product(Base):
    """Representa um produto cadastrado no estoque."""

    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint(
            "cost_price >= 0",
            name="ck_products_cost_price_non_negative",
        ),
        CheckConstraint(
            "sale_price >= 0",
            name="ck_products_sale_price_non_negative",
        ),
        CheckConstraint(
            "stock_quantity >= 0",
            name="ck_products_stock_non_negative",
        ),
        CheckConstraint(
            "min_stock >= 0",
            name="ck_products_min_stock_non_negative",
        ),
    )

    id: Mapped[int] = mapped_column(
    Integer,
    primary_key=True,
)

    sku: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    supplier_id: Mapped[int | None] = mapped_column(
        ForeignKey("suppliers.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    cost_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        default=Decimal("0.00"),
        server_default=text("0"),
        nullable=False,
    )

    sale_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        default=Decimal("0.00"),
        server_default=text("0"),
        nullable=False,
    )

    stock_quantity: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        default=Decimal("0.000"),
        server_default=text("0"),
        nullable=False,
    )

    min_stock: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        default=Decimal("0.000"),
        server_default=text("0"),
        nullable=False,
    )

    unit: Mapped[str] = mapped_column(
        String(20),
        default="un",
        server_default=text("'un'"),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=text("true"),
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
    # Relacionamentos
    category: Mapped["Category"] = relationship(
        back_populates="products",
        passive_deletes="all",
    )

    supplier: Mapped["Supplier | None"] = relationship(
        back_populates="products",
        passive_deletes="all",
    )

    stock_movements: Mapped[list["StockMovement"]] = relationship(
        back_populates="product",
        passive_deletes="all",
    )

    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="product",
        passive_deletes="all",
    )
