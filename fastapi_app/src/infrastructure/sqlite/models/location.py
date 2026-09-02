from src.infrastructure.sqlite.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from sqlalchemy import func

class Location(Base):
    __tablename__ = 'locations'

    name: Mapped[str] = mapped_column(primary_key=True, unique=True, nullable=False)
    is_published: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(default=func.now())
