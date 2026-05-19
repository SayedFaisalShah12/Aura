from app.database.database import get_database
from app.models.user import UserModel
from app.schemas.user import UserCreate
from typing import Optional
from bson import ObjectId

class UserRepository:
    def __init__(self):
        # We access the collection lazily or via the get_database() mechanism
        pass

    @property
    def collection(self):
        return get_database()["users"]

    async def create_user(self, user: UserCreate) -> UserModel:
        # In a real app, hash the password here
        hashed_pw = user.password + "_hashed" 
        
        user_model = UserModel(
            email=user.email,
            hashed_password=hashed_pw,
            preferences=user.preferences
        )
        
        user_dict = user_model.model_dump(by_alias=True)
        result = await self.collection.insert_one(user_dict)
        user_model.id = result.inserted_id
        return user_model

    async def get_user_by_email(self, email: str) -> Optional[UserModel]:
        user_doc = await self.collection.find_one({"email": email})
        if user_doc:
            return UserModel(**user_doc)
        return None

    async def get_user_by_id(self, user_id: str) -> Optional[UserModel]:
        if not ObjectId.is_valid(user_id):
            return None
        user_doc = await self.collection.find_one({"_id": ObjectId(user_id)})
        if user_doc:
            return UserModel(**user_doc)
        return None

    async def update_user_preferences(self, user_id: str, preferences: dict) -> Optional[UserModel]:
        if not ObjectId.is_valid(user_id):
            return None
        
        result = await self.collection.find_one_and_update(
            {"_id": ObjectId(user_id)},
            {"$set": {"preferences": preferences}},
            return_document=True
        )
        
        if result:
            return UserModel(**result)
        return None
