from typing import Type
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.models.location import Location
from schemas.classes import Location as LocationSchema


class LocationRepository:
    def __init__(self):
        self._model: Type[Location] = Location

    def get(self, session: Session, name: str) -> Location:
        query = (
            session.query(self._model)
            .where(self._model.name == name)
        )
        return query.scalar()

    def post(self, session: Session, new_location: LocationSchema) -> Location:
        db_location = Location(**new_location.dict())
        session.add(db_location)
        session.commit()
        session.refresh(db_location)
        return db_location

