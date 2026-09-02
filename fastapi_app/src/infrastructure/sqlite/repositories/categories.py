from typing import Type
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.models.category import Category
from schemas.classes import Category as CategorySchema


class CategoryRepository:
    def __init__(self):
        self._model: Type[Category] = Category

    def get(self, session: Session, name: str) -> Category:
        query = (
            session.query(self._model)
            .where(self._model.name == name)
        )
        return query.scalar()

    def post(self, session: Session, new_category: CategorySchema) -> Category:
        db_category = Category(**new_category.dict())
        session.add(db_category)
        session.commit()
        session.refresh(db_category)
        return db_category