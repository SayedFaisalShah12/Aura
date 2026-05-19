from app.database.database import get_database
from app.models.location import LocationModel
from app.schemas.location import LocationCreate
from typing import List
from bson import ObjectId

class LocationRepository:
    @property
    def collection(self):
        return get_database()["locations"]

    async def create_location(self, location: LocationCreate) -> LocationModel:
        location_model = LocationModel(
            user_id=location.user_id,
            name=location.name,
            lat=location.lat,
            lon=location.lon
        )
        result = await self.collection.insert_one(location_model.model_dump(by_alias=True))
        location_model.id = result.inserted_id
        return location_model

    async def get_user_locations(self, user_id: str) -> List[LocationModel]:
        cursor = self.collection.find({"user_id": user_id})
        locations = []
        async for doc in cursor:
            locations.append(LocationModel(**doc))
        return locations

    async def delete_location(self, location_id: str, user_id: str) -> bool:
        if not ObjectId.is_valid(location_id):
            return False
        result = await self.collection.delete_one({"_id": ObjectId(location_id), "user_id": user_id})
        return result.deleted_count > 0
