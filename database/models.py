from sqlalchemy import String, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from database.connection import Base

# Tabela dos Produtos:
class Product(Base):
    __tablename__= 'products'

    def __repr__(self):
        return (f"<Product(id={self.id}, sku='{self.sku}', name='{self.name}', "
                f"price={self.price}, cost={self.cost}, stock={self.stock})>")

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    sku: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    price: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    cost: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    stock: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey('categories.category_id'),
        nullable=False,
    )

    category: Mapped["Category"] = relationship(
        back_populates='products',
    )

    sale: Mapped[list["Sale"]] = relationship(
        back_populates="products",
    )

# Tabela de Categorias:
class Category(Base):
    __tablename__ = 'categories'

    def __repr__(self) -> str:
        return (f"<Category(id={self.category_id}, name='{self.category_name}',"
                f"description='{self.category_description}')>")

    category_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    category_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
    )

    category_description: Mapped[str] = mapped_column(
        String(200),
    )

    products: Mapped[list["Product"]] = relationship(
        back_populates="category",
    )


# Tabela de Vendas:
class Sale(Base):
    __tablename__ = 'sales'

    def __repr__(self) -> str:
        return (f"<Sale(sale_id={self.sale_id}, product_id='{self.product_id}',"
                f"quantity='{self.quantity}'), unit_price='{self.unit_price}',"
                f"sale_date='{self.sale_date}')>")

    sale_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey('products.id'),
        nullable=False,
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    unit_price: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    sale_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(),
    )

    product: Mapped["Product"] = relationship(
        Product,
        back_populates="sales",
    )