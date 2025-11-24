from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime


class UserCreate(BaseModel):
    """Schema for creating a new user."""
    full_name: str = Field(...)
    phone_number: str = Field(...)
    password: str = Field(..., min_length=6)
    email: Optional[EmailStr] = None


class UserUpdate(BaseModel):
    """Schema for updating an existing user. All fields optional."""
    full_name: Optional[str] = None
    phone_number: Optional[str] = None
    password: Optional[str] = Field(None, min_length=6)
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None


class UserResponse(BaseModel):
    """Response schema for returning user information."""
    id: int
    full_name: str
    phone_number: str
    email: Optional[EmailStr]
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class UserListResponse(BaseModel):
    """Wrapper response containing a list of users."""
    users: List[UserResponse]


class PasswordChange(BaseModel):
    new_password: str = Field(..., min_length=6)
