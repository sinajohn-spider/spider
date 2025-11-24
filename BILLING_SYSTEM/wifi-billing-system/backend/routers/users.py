"""
Users Router

This module defines the FastAPI routes for managing users.

Features:
- Fetch current logged-in user info
- List all users (admin only)
- Update user profile
- Deactivate a user (admin only)

Dependencies:
- FastAPI
- SQLAlchemy ORM session
- JWT authentication and role-based authorization
- User model from backend.models.user
- Utility functions from backend.utils.helpers

Example usage:

    from fastapi import FastAPI
    from backend.routers import users

    app = FastAPI()
    app.include_router(users.router, prefix="/users", tags=["Users"])
"""


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from backend.models.user import User
from backend.database import get_db
from backend.utils.helpers import create_response
from backend.utils.jwt_handler import decode_jwt_token
from backend.routers.auth import get_current_user, get_current_admin_user


router = APIRouter()

# ----------------------
# Public / Authenticated Routes
# ----------------------

@router.get("/me", summary="Get current user info")
async def read_current_user(current_user: User = Depends(get_current_user)):
    """
    Retrieve information about the currently logged-in user.
    """
    return create_response(status=True, message="User info retrieved", data=current_user.to_dict())

# ----------------------
# Admin-only Routes
# ----------------------

@router.get("/", summary="List all users", response_model=List[dict])
async def list_users(db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    """
    List all users. Only accessible by admin users.
    """
    users = db.query(User).all()
    users_data = [u.to_dict() for u in users]
    return create_response(status=True, message=f"{len(users_data)} users found", data={"users": users_data})

@router.put("/{user_id}/deactivate", summary="Deactivate a user")
async def deactivate_user(user_id: int, db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    """
    Deactivate a user account by ID. Only admins can perform this action.
    """
    success = User.deactivate(db, user_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return create_response(status=True, message=f"User {user_id} deactivated successfully")


@router.put("/{user_id}/update", summary="Update user profile")
async def update_user_profile(
    user_id: int,
    username: str = None,
    email: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update the profile of the logged-in user. Users can only update their own profiles.
    """
    if current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot update other user's profile")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if username:
        user.username = username
    if email:
        user.email = email

    db.commit()
    db.refresh(user)

    return create_response(status=True, message="User profile updated successfully", data=user.to_dict())

# ----------------------

