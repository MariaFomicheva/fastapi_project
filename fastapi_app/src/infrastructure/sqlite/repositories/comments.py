from typing import Type
from sqlalchemy.orm import Session
from infrastructure.sqlite.models.comment import Comment


class CommentRepository:
    def __init__(self):
        self._model: Type[Comment] = Comment

    def get(self, session: Session, comment_id: str) -> Comment:
        query = (
            session.query(self._model)
            .where(self._model.id == comment_id)
        )

        return query.scalar()