from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class UserRegister(BaseModel):
    """Schema for user registration requests."""
    full_name: str = Field(...)
    phone_number: str = Field(...)
    password: str = Field(..., min_length=6)
    email: Optional[EmailStr] = None


class UserLogin(BaseModel):
    """Schema for user login requests."""
    phone_number: str
    password: str


class Token(BaseModel):
    """Schema representing an access token response."""
    access_token: str
    token_type: str = Field(default="bearer")


class TokenData(BaseModel):
    """Schema for data contained in a decoded token."""
    user_id: Optional[int] = None


class PasswordReset(BaseModel):
    """Schema for password reset via phone number."""
    phone_number: str
    new_password: str = Field(..., min_length=6)


# Backwards compatible aliases (existing code may reference these names)
UserCreate = UserRegister
LoginRequest = UserLogin
TokenResponse = Token

class UserRead(BaseModel):
    id: int
    full_name: str
    phone_number: str
    email: Optional[EmailStr]
    is_active: bool

    class Config:
        orm_mode = True


class ResetRequest(BaseModel):
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None


class ResetConfirm(BaseModel):
    token: str
    new_password: str = Field(..., min_length=6)
