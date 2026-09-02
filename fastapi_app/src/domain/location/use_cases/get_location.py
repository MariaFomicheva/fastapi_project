from infrastructure.sqlite.database import database
from infrastructure.sqlite.repositories.locations import LocationRepository
from schemas.classes import Location as LocationSchema


class GetLocationUseCase:
    def __init__(self):
        self._database = database
        self._repo = LocationRepository()

    async def execute(self, name: str) -> LocationSchema:
        with self._database.session() as session:
            location = self._repo.get(session=session, name=name)

        return LocationSchema.model_validate(obj=location)