from typing import Type
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.models.user import User
from schemas.classes import User as UserSchema


class UserRepository:
    def __init__(self):
        self._model: Type[User] = User

    def get(self, session: Session, username: str) -> User:
        query = (
            session.query(self._model)
            .where(self._model.username == username)
        )
        return query.scalar()

    def post(self, session: Session, new_user: UserSchema) -> User:
        db_user = User(**new_user.dict())
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        return db_user

