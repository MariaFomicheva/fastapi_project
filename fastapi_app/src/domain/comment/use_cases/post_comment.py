from infrastructure.sqlite.database import database
from infrastructure.sqlite.repositories.comments import CommentRepository
from schemas.classes import Comment as CommentSchema

class PostCommentUseCase:
    def __init__(self):
        self._database = database
        self._repo = CommentRepository()

    async def execute(self, new_comment: CommentSchema) -> CommentSchema:
        with self._database.session() as session:
            comment = self._repo.post(session=session, new_comment=new_comment)

        return CommentSchema.model_validate(obj=comment)
