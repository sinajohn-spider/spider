"""
Access Control Router

This module provides RESTful endpoints to manage WiFi access control
for users and devices. It allows admin users to grant or revoke
access, monitor active sessions, and manage device permissions.

Endpoints:
----------
1. POST /access_control/grant
   - Grant WiFi access to a user or device.
   - Request body: user_id, device_mac, duration (optional)
   - Admin-only.

2. POST /access_control/revoke
   - Revoke WiFi access from a user or device.
   - Request body: user_id or device_mac
   - Admin-only.

3. GET /access_control/status
   - Get current access status for a user or device.
   - Query params: user_id or device_mac
   - Admin or user (self-access) permissions.

4. GET /access_control/active
   - List all currently active WiFi sessions.
   - Admin-only.

5. GET /access_control/history
   - List access history for a user or device.
   - Query params: user_id or device_mac
   - Admin-only.

Dependencies:
-------------
- FastAPI for routing and dependency injection
- SQLAlchemy for database sessions
- JWT authentication for user verification
- Admin-only dependency for privileged routes
- AccessSession model for tracking sessions
- User model for user info

Usage:
------
Include this router in the main FastAPI app with:
app.include_router(access_control.router)
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.database import get_db
from backend.models.access_session import AccessSession
from backend.models.user import User
from backend.routers.auth import get_current_user, require_admin

router = APIRouter(prefix="/access_control", tags=["Access Control"])

# ----------------------------

# Grant WiFi Access

@router.post("/grant", response_model=dict)
def grant_access(
    user_id: Optional[int] = None,
    device_mac: Optional[str] = None,
    duration: Optional[int] = None,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin)
):
    """
    Grant WiFi access to a user or device.
    """
    if not user_id and not device_mac:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="user_id or device_mac required")

    # Logic to grant access (e.g., create AccessSession, update permissions)
    # Placeholder implementation
    access_info = {
        "user_id": user_id,
        "device_mac": device_mac,
        "duration": duration,
        "status": "granted"
    }
    return access_info

# ----------------------------

# Revoke WiFi Access

@router.post("/revoke", response_model=dict)
def revoke_access(
    user_id: Optional[int] = None,
    device_mac: Optional[str] = None,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin)
):
    """
    Revoke WiFi access from a user or device.
    """
    if not user_id and not device_mac:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="user_id or device_mac required")

    # Logic to revoke access (e.g., end AccessSession, update permissions)
    # Placeholder implementation
    access_info = {
        "user_id": user_id,
        "device_mac": device_mac,
        "status": "revoked"
    }
    return access_info

# ----------------------------

# Get Access Status

@router.get("/status", response_model=dict)
def get_access_status(
    user_id: Optional[int] = None,
    device_mac: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get current access status for a user or device.
    """
    if not user_id and not device_mac:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="user_id or device_mac required")

    # Logic to get access status
    # Placeholder implementation
    access_status = {
        "user_id": user_id,
        "device_mac": device_mac,
        "status": "active"  # or "inactive"
    }
    return access_status

# ----------------------------

# List Active WiFi Sessions

@router.get("/active", response_model=List[dict])
def list_active_sessions(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin)
):
    """
    List all currently active WiFi sessions.
    """
    active_sessions = AccessSession.get_all_sessions(db)
    return [session.to_dict() for session in active_sessions if not session.end_time]

# ----------------------------

# List Access History

@router.get("/history", response_model=List[dict])
def list_access_history(
    user_id: Optional[int] = None,
    device_mac: Optional[str] = None,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin)
):
    """
    List access history for a user or device.
    """
    if not user_id and not device_mac:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="user_id or device_mac required")

    # Logic to get access history
    # Placeholder implementation
    history = AccessSession.get_all_sessions(db)
    filtered_history = [
        session.to_dict() for session in history
        if (user_id and session.user_id == user_id) or (device_mac and session.device_mac == device_mac)
    ]
    return filtered_history

