"""
Authentication Router

This module defines the FastAPI routes for user authentication.

Features:
- User login via username/email and password
- JWT token issuance on successful login
- Token refresh endpoint (optional)
- Logout endpoint (optional, e.g., token blacklisting)

Dependencies:
- FastAPI
- SQLAlchemy ORM session
- JWT utilities from backend.utils.jwt_handler
- User model from backend.models.user
- Password hashing utilities from backend.utils.hashing
- Helper functions from backend.utils.helpers

Security:
- JWT access tokens are used for protecting endpoints
- Passwords are hashed and verified using bcrypt via Passlib
- Role-based authorization can be applied via JWT claims

Example usage:

    from fastapi import FastAPI
    from backend.routers import auth

    app = FastAPI()
    app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
"""


from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.utils.hashing import verify_password
from backend.utils.jwt_handler import create_access_token
from backend.utils.helpers import get_user_by_username_or_email


from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from backend.utils.jwt_handler import decode_jwt_token


router = APIRouter()

@router.post("/login", summary="Login a user and return access token")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Authenticate a user with username/email and password.

    Returns:
        dict: { "access_token": str, "token_type": "bearer", "user": {id, username, email, role} }

    Raises:
        HTTPException: 401 if credentials are invalid or user is disabled
    """
    user: User = get_user_by_username_or_email(db, form_data.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    if user.role == "disabled":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is disabled"
        )

    if not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    token_data = {
        "sub": str(user.id),
        "role": user.role
    }
    access_token = create_access_token(token_data)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user.to_dict()
    }



oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    payload = decode_jwt_token(token)
    user = User.get(id=payload.get("sub"))  # example lookup
    if not user:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return user

def get_current_admin_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough privileges")
    return current_user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    """
    Dependency to ensure the current user is an admin.
    Raises 403 if user is not an admin.
    """
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have enough privileges"
        )
    return current_user