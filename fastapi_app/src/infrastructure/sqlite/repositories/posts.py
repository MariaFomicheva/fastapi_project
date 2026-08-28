from typing import Type
from sqlalchemy.orm import Session
from infrastructure.sqlite.models.post import Post


class PostRepository:
    def __init__(self):
        self._model: Type[Post] = Post

    def get(self, session: Session, post_id: str) -> Post:
        query = (
            session.query(self._model)
            .where(self._model.id == post_id)
        )

        return query.scalar()