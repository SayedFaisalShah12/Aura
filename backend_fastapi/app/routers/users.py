from fastapi import APIRouter, HTTPException, status
from app.schemas.user import UserCreate, UserResponse, UserPreferencesUpdate
from app.repositories.user_repository import UserRepository

router = APIRouter()
user_repo = UserRepository()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    existing_user = await user_repo.get_user_by_email(user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    new_user = await user_repo.create_user(user)
    return UserResponse(
        id=str(new_user.id),
        email=new_user.email,
        preferences=new_user.preferences
    )

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    user = await user_repo.get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=str(user.id),
        email=user.email,
        preferences=user.preferences
    )

@router.patch("/{user_id}/preferences", response_model=UserResponse)
async def update_preferences(user_id: str, prefs_update: UserPreferencesUpdate):
    updated_user = await user_repo.update_user_preferences(user_id, prefs_update.preferences)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=str(updated_user.id),
        email=updated_user.email,
        preferences=updated_user.preferences
    )
