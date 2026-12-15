from database.connection import Session
from database.models import Product, Sale
from sqlalchemy import select, delete, func
from sqlalchemy.orm import selectinload


class SaleRepository:
    def registrar_venda(self, sale) -> None:
        with Session() as session:
            session.add(sale)
            session.commit()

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
