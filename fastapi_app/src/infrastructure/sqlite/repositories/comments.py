from typing import Type
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.models.comment import Comment
from schemas.classes import Comment as CommentSchema

class CommentRepository:
    def __init__(self):
        self._model: Type[Comment] = Comment

    def get(self, session: Session, comment_id: int) -> Comment:
        query = (
            session.query(self._model)
            .where(self._model.id == comment_id)
        )
        return query.scalar()

    def post(self, session: Session, new_comment: CommentSchema) -> Comment:
        db_comment = Comment(**new_comment.dict())
        session.add(db_comment)
        session.commit()
        session.refresh(db_comment)
        return db_comment

