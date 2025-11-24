from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class AccessSessionBase(BaseModel):
    """Base fields shared by session schemas (optional metadata)."""
    device_mac: Optional[str] = None
    device_ip: Optional[str] = None
    device_name: Optional[str] = None
    user_agent: Optional[str] = None


class AccessSessionCreate(AccessSessionBase):
    """Request schema to create a new access session."""
    user_id: int
    duration_hours: int = Field(..., gt=0, description="Duration in hours (must be positive)")


class AccessSessionExtend(BaseModel):
    """Internal schema: extend a session using minutes (kept for backward compatibility)."""
    additional_minutes: int = Field(..., gt=0)


class AccessSessionRead(AccessSessionBase):
    """Full read model for AccessSession (ORM mode enabled)."""
    id: int
    user_id: int
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    is_active: bool
    is_paused: bool
    remaining_time: Optional[str]
    bytes_sent: Optional[int]
    bytes_received: Optional[int]
    amount_charged: Optional[float]
    currency: Optional[str]

    class Config:
        orm_mode = True


# ------------------------------------------------------------------
# Schemas requested: SessionCreate, SessionResponse, SessionExtend,
# SessionStatus, SessionListResponse
# ------------------------------------------------------------------


class SessionCreate(BaseModel):
    """Pydantic schema to create a session via API.

    Fields:
        - user_id: int
        - duration_hours: int (positive)
        - device_mac: Optional[str]
        - device_ip: Optional[str]
    """
    user_id: int
    duration_hours: int = Field(..., gt=0)
    device_mac: Optional[str] = None
    device_ip: Optional[str] = None


class SessionResponse(BaseModel):
    """API response schema representing an access session."""
    id: int
    user_id: int
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    is_active: bool
    device_mac: Optional[str] = None
    device_ip: Optional[str] = None

    class Config:
        orm_mode = True


class SessionExtend(BaseModel):
    """Request schema to extend a session by hours."""
    session_id: int
    additional_hours: int = Field(..., gt=0)


class SessionStatus(BaseModel):
    """Status schema returning activity and remaining time for a session."""
    session_id: int
    is_active: bool
    remaining_time: str


class SessionListResponse(BaseModel):
    """Wrapper response containing a list of sessions."""
    sessions: List[SessionResponse]

