from typing import Type
from sqlalchemy.orm import Session
from infrastructure.sqlite.models.category import Category


class CategoryRepository:
    def __init__(self):
        self._model: Type[Category] = Category

    def get(self, session: Session, name: str) -> Category:
        query = (
            session.query(self._model)
            .where(self._model.name == name)
        )

        return query.scalar()