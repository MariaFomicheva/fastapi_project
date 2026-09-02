from infrastructure.sqlite.database import database
from infrastructure.sqlite.repositories.locations import LocationRepository
from schemas.classes import Location as LocationSchema

class PostLocationUseCase:
    def __init__(self):
        self._database = database
        self._repo = LocationRepository()

    async def execute(self, new_location: LocationSchema) -> LocationSchema:
        with self._database.session() as session:
            location = self._repo.post(session=session, new_location=new_location)

        return LocationSchema.model_validate(obj=location)
