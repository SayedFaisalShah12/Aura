from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Dict, Any

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    preferences: Optional[Dict[str, Any]] = Field(default_factory=dict)

class UserResponse(BaseModel):
    id: str
    email: EmailStr
    preferences: Dict[str, Any]

    class Config:
        from_attributes = True

class UserPreferencesUpdate(BaseModel):
    preferences: Dict[str, Any]
