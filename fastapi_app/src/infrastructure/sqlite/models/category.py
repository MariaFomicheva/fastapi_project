from src.infrastructure.sqlite.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from sqlalchemy import func

class Category(Base):
    __tablename__ = 'categories'

    name: Mapped[str] = mapped_column(primary_key=True, nullable=False, unique=True)
    description: Mapped[str] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(default=func.now())
    is_published: Mapped[bool] = mapped_column(default=True)

