from infrastructure.sqlite.database import database
from infrastructure.sqlite.repositories.comments import CommentRepository
from schemas.classes import Comment as CommentSchema


class GetCommentUseCase:
    def __init__(self):
        self._database = database
        self._repo = CommentRepository()

    async def execute(self, comment_id: int) -> CommentSchema:
        with self._database.session() as session:
            comment = self._repo.get(session=session, comment_id=comment_id)

        return CommentSchema.model_validate(obj=comment)