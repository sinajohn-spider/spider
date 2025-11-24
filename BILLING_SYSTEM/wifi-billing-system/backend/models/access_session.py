"""
Access Sessions Router / Model
==============================

This module handles the tracking and management of WiFi access sessions for users.

Responsibilities:
-----------------
1. Record when a user connects to the WiFi.
2. Record when a user disconnects from the WiFi.
3. Track the duration of each session.
4. Associate sessions with users.
5. Optionally store metadata like device IP, MAC address, or session token.

Endpoints / Operations:
----------------------
1. POST /access_sessions/start
   - Create a new access session when a user connects.
   - Requires JWT authentication.
   - Body parameters:
     - device_ip (str, optional): IP of the connecting device.
     - device_mac (str, optional): MAC address of the connecting device.
   - Returns: JSON of the created session including start_time.

2. POST /access_sessions/end
   - Mark an existing session as ended.
   - Requires JWT authentication.
   - Body parameters:
     - session_id (int): The ID of the session to close.
   - Returns: JSON of the updated session including end_time and duration.

3. GET /access_sessions/
   - Retrieve all sessions of the logged-in user.
   - Requires JWT authentication.
   - Returns: List of sessions in JSON format.

4. GET /access_sessions/all
   - Admin-only: Retrieve all access sessions in the system.
   - Requires JWT authentication with admin privileges.
   - Returns: List of all sessions.

Model:
------
- id: Integer primary key.
- user_id: Foreign key to the User table.
- start_time: DateTime of session start.
- end_time: DateTime of session end (nullable until session ends).
- duration: Float, calculated as difference between end_time and start_time (in seconds).
- device_ip: Optional string for device IP.
- device_mac: Optional string for device MAC.

Notes:
------
- All endpoints require JWT-based authentication.
- Admin-only endpoints are restricted to users with role='admin'.
- Session duration is automatically calculated when ending a session.
"""


from sqlalchemy import Column, Integer, DateTime, Float, String, ForeignKey, func
from sqlalchemy.orm import relationship, Session
from typing import Optional, Dict, Any
from backend.database import Base
from backend.models.user import User

class AccessSession(Base):
    __tablename__ = "access_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    start_time = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=True)
    duration = Column(Float, nullable=True)  # Duration in seconds
    device_ip = Column(String, nullable=True)
    device_mac = Column(String, nullable=True)

    # Relationship to User
    user = relationship("User", backref="access_sessions")

    # ----------------------
    # Instance helpers
    # ----------------------
    def end_session(self) -> None:
        """Mark the session as ended and calculate duration."""
        self.end_time = func.now()
        if self.start_time and self.end_time:
            self.duration = (self.end_time - self.start_time).total_seconds()

    def to_dict(self) -> Dict[str, Any]:
        """Serialize access session to a JSON-friendly dict."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "username": self.user.username if self.user else None,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "duration": self.duration,
            "device_ip": self.device_ip,
            "device_mac": self.device_mac,
        }

    # ----------------------
    # Class helpers (DB convenience)
    # ----------------------
    @classmethod
    def create(
        cls,
        db: Session,
        user_id: int,
        device_ip: Optional[str] = None,
        device_mac: Optional[str] = None
    ) -> "AccessSession":
        """Create and persist a new Access Session."""
        session = cls(
            user_id=user_id,
            device_ip=device_ip,
            device_mac=device_mac
        )
        db.add(session)
        db.commit()
        db.refresh(session)
        return session
    
    @classmethod
    def get_user_sessions(cls, db: Session, user_id: int) -> list["AccessSession"]:
        return db.query(cls).filter(cls.user_id == user_id).all()
    
    @classmethod
    def get_all_sessions(cls, db: Session) -> list["AccessSession"]:
        return db.query(cls).all()
    
    @classmethod
    def get_by_id(cls, db: Session, session_id: int) -> Optional["AccessSession"]:
        return db.query(cls).filter(cls.id == session_id).first()
    
    @classmethod
    def end_session_by_id(cls, db: Session, session_id: int) -> Optional["AccessSession"]:
        session = db.query(cls).filter(cls.id == session_id).first()
        if session and not session.end_time:
            session.end_session()
            db.add(session)
            db.commit()
            db.refresh(session)
        return session
    
# ----------------------------

# End of access_session.py
