from database.connection import Session
from database.models import Product, Category
from sqlalchemy import select, delete, func
from sqlalchemy.orm import selectinload, join

class ProductRepository:
    def cadastrar(self, produto):
        with Session() as session:
            session.add(produto)
            session.commit()

    def listar(self) -> list[Product]:
        with Session() as session:
            stmt = select(Product).options(selectinload(Product.category)) # stmt abreviação de "statement"
            return session.scalars(stmt).all()

    def atualizar(self, sku, novo_nome, novo_preco, novo_custo, novo_estoque, nova_categoria) -> Product | None:
        with Session() as session:
            stmt = select(Product).where(Product.sku == sku)
            product = session.scalar(stmt)

            if novo_preco < 0 or novo_preco < 0:
                raise ValueError("Os valores de custo e preço não podem ser negativos!")

            if novo_estoque < 0:
                raise ValueError("O estoque não pode ser negativo!")

            if product:
                product.name = novo_nome
                product.price = novo_preco
                product.cost = novo_custo
                product.stock = novo_estoque
                product.category = nova_categoria

                session.commit()
                return product
            else:
                return None

    def buscar(self, sku: str):
        with Session() as session:
            stmt = select(Product).where(Product.sku == sku)
            return session.scalar(stmt)

    def remover(self, sku: str):
        with Session() as session:
            stmt = delete(Product).where(Product.sku == sku)

            result = session.execute(stmt)
            session.commit()

            return result.rowcount > 0

    def listar_por_categoria(self, category_name: str):

        with Session() as session:
            stmt = (select(Product).join(Product.category)
                    .where(Category.category_name == category_name)
                    .options(selectinload(Product.category))
                    )

            produtos = session.scalars(stmt).all()

            return produtos

    def listar_estoque_baixo(self, limite: int = 10) -> list[Product]:
        with Session() as session:
            stmt = select(Product).where(Product.stock <= limite)
            return session.scalars(stmt).all()

    def calcular_valor_estoque(self) -> int:
        with Session() as session:
            stmt = (select(func.sum(Product.price * Product.stock)))
            return session.execute(stmt).scalar() or 0

    def calcular_valor_estoque_por_categoria(self) -> dict[str, int]:
        with Session() as session:
            stmt = (
                select(Category.category_name, func.sum(
                Product.price * Product.stock),
                ).join(Product.category)
                .group_by(Category.category_name)
                    )
            resultados = session.execute(stmt).all()
            return {categoria: (total or 0) for categoria, total in resultados}

    def buscar_produto_mais_barato(self) -> Product | None:
        with Session() as session:
            stmt = select(Product).order_by(Product.price.asc()).limit(1)
            return session.scalars(stmt).first()

    def buscar_produto_mais_caro(self) -> Product | None:
        with Session() as session:
            stmt = select(Product).order_by(Product.price.desc()).limit(1)
            return session.scalars(stmt).first()


