from typing import Type
from sqlalchemy.orm import Session
from infrastructure.sqlite.models.location import Location


class LocationRepository:
    def __init__(self):
        self._model: Type[Location] = Location

    def get(self, session: Session, name: str) -> Location:
        query = (
            session.query(self._model)
            .where(self._model.name == name)
        )

        return query.scalar()