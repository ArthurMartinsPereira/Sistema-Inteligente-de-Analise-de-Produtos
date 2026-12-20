from database.connection import Session
from database.models import Product, Sale
from sqlalchemy import select, delete, func
from sqlalchemy.orm import selectinload


class SaleRepository:
    def registrar_venda(self, sku: str, quantidade: int) -> None:
        with Session() as session:
            try:
                stmt = select(Product).where(Product.sku == sku)
                produto = session.scalar(stmt)

                if not produto:
                    return None

                if quantidade <= 0:
                    raise ValueError("Quantidade deve ser maior que zero!")

                if produto.stock < quantidade:
                     raise ValueError("Estoque Insuficiente!")

                venda = Sale(
                    product = produto,
                    quantity = quantidade,
                    unit_price = produto.price
                )

                produto.stock -= quantidade
                session.add(venda)
                session.commit()
                return venda

            except Exception:
                session.rollback()
                raise

    def listar_vendas(self):
        with Session() as session:
            stmt = select(Sale)
            return session.scalars(stmt).all()

    def buscar_vendas_por_produto(self, sku: str) -> str:
        with Session() as session:
            stmt = (
                select(Sale).options(selectinload(Sale.product))
                .where(Sale.product.has(Product.sku == sku)))

            return session.scalars(stmt).all()

    def calcular_receita_total(self):
        with Session() as session:
            stmt = (select(func.sum(Sale.quantity * Sale.unit_price)))
            return session.execute(stmt).scalar() or 0

    def calcular_quantidade_vendida(self):
        with Session() as session:
            stmt = select(func.sum(Sale.quantity))
            return session.scalar(stmt) or 0
