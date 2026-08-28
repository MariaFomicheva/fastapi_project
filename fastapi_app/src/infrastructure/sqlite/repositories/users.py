from typing import Type
from sqlalchemy.orm import Session
from infrastructure.sqlite.models.user import User


class UserRepository:
    def __init__(self):
        self._model: Type[User] = User

    def get(self, session: Session, username: str) -> User:
        query = (
            session.query(self._model)
            .where(self._model.username == username)
        )

        return query.scalar()