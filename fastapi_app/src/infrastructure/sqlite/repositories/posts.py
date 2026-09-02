from typing import Type
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.models.post import Post
from schemas.classes import Post as PostSchema

class PostRepository:
    def __init__(self):
        self._model: Type[Post] = Post

    def get(self, session: Session, post_id: int) -> Post:
        query = (
            session.query(self._model)
            .where(self._model.id == post_id)
        )
        return query.scalar()

    def post(self, session: Session, new_post: PostSchema) -> Post:
        db_post = Post(**new_post.dict())
        session.add(db_post)
        session.commit()
        session.refresh(db_post)
        return db_post