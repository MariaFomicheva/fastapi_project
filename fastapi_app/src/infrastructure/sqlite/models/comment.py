from src.infrastructure.sqlite.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from sqlalchemy import func, ForeignKey

class Comment(Base):
    __tablename__ = 'comments'

    id: Mapped[int] = mapped_column(primary_key=True, nullable=False, unique=True)
    text: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now())
    author: Mapped[str] = mapped_column(ForeignKey("users.username"))
    post: Mapped[int] = mapped_column(ForeignKey("posts.id"))

