"""
Admin Router

This module provides API endpoints accessible only by admin users.
Endpoints:
- GET /admin/users : Retrieve a list of all users.
- GET /admin/user/{user_id} : Get details of a specific user by ID.
- DELETE /admin/user/{user_id} : Delete a user by ID.
- PUT /admin/user/{user_id}/role : Update the role of a user (e.g., promote to admin or disable user).

All routes require a valid JWT token with 'admin' privileges.
"""


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List


from backend.database import get_db
from backend.models.user import User
from backend.routers.auth import get_current_user, require_admin

router = APIRouter(prefix="/admin", tags=["Admin"])

# ----------------------------

@router.get("/users", response_model=List[dict])
def get_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Retrieve a list of all users.
    Admin-only access.
    """     

    users = db.query(User).all()
    return [user.to_dict() for user in users]

# ----------------------------

@router.get("/user/{user_id}", response_model=dict)
def get_user_details(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Get details of a specific user by ID.
    Admin-only access.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user.to_dict()

# ----------------------------

@router.delete("/user/{user_id}", response_model=dict)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Delete a user by ID.
    Admin-only access.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()
    return {"detail": "User deleted successfully"}

# ----------------------------

@router.put("/user/{user_id}/role", response_model=dict)
def update_user_role(
    user_id: int,
    new_role: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Update the role of a user (e.g., promote to admin or disable user).
    Admin-only access.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    user.role = new_role
    db.add(user)
    db.commit()
    db.refresh(user)
    return user.to_dict()

# ----------------------------

