from fastapi import APIRouter, HTTPException, status, Query
from typing import List
from app.schemas.location import LocationCreate, LocationResponse
from app.repositories.location_repository import LocationRepository

router = APIRouter()
location_repo = LocationRepository()

@router.post("/", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
async def save_location(location: LocationCreate):
    """Save a new favorite location for a user"""
    new_location = await location_repo.create_location(location)
    return LocationResponse(
        id=str(new_location.id),
        user_id=new_location.user_id,
        name=new_location.name,
        lat=new_location.lat,
        lon=new_location.lon
    )

@router.get("/{user_id}", response_model=List[LocationResponse])
async def get_saved_locations(user_id: str):
    """Retrieve all saved locations for a specific user"""
    locations = await location_repo.get_user_locations(user_id)
    return [
        LocationResponse(
            id=str(loc.id),
            user_id=loc.user_id,
            name=loc.name,
            lat=loc.lat,
            lon=loc.lon
        ) for loc in locations
    ]

@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_saved_location(
    location_id: str, 
    user_id: str = Query(..., description="User ID associated with the location")
):
    """Delete a specific saved location"""
    success = await location_repo.delete_location(location_id, user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Location not found or unauthorized to delete"
        )
    return None
