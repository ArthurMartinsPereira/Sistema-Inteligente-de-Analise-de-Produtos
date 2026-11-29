from database.models import Category
from database.connection import Session
from sqlalchemy import select, delete
from sqlalchemy.orm import selectinload

class CategoryRepository:
    def cadastrar(self, categoria: Category) -> None:
        with Session() as session:
            session.add(categoria)
            session.commit()

    def listar(self) -> list[Category]:
        with Session() as session:
            stmt = select(Category)
            return session.scalars(stmt).all()

    def buscar(self, name: str) -> Category | None:
        with Session() as session:
            stmt = select(Category).where(Category.category_name == name)
            return session.scalar(stmt)

    def remover(self, name: str) -> bool:
        with Session() as session:
            stmt = delete(Category).where(Category.category_name == name)
            result = session.execute(stmt)
            session.commit()
            return result.rowcount > 0

    def busca_avancada(self, name: str) -> Category | None:
        with Session() as session:
            stmt = (
                select(Category)
                .options(selectinload(Category.products))
                .where(Category.category_name == name)
            )
            categoria = session.scalars(stmt).first()

            return categoria

    def listar_avancado(self) -> list[Category]:
        with Session() as session:
            stmt = (select(Category)
                    .options(selectinload(Category.products))
                    )
            categorias = session.scalars(stmt).all()

            return categorias

