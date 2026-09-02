from src.infrastructure.sqlite.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from sqlalchemy import func, ForeignKey

class Post(Base):
    __tablename__ = 'posts'

    id: Mapped[int] = mapped_column(primary_key=True, nullable=False, unique=True)
    author: Mapped[str] = mapped_column(ForeignKey("users.username"))
    title: Mapped[str] = mapped_column(nullable=False)
    text: Mapped[str] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(default=func.now())
    location: Mapped[str] = mapped_column(ForeignKey("locations.name"))
    category: Mapped[str] = mapped_column(ForeignKey("categories.name"))
    image: Mapped[str] = mapped_column(nullable=True)
    pub_date: Mapped[datetime] = mapped_column(default=func.now())
    is_published: Mapped[bool] = mapped_column(default=True)

