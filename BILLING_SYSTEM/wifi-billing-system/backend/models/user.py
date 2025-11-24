from typing import Optional, Dict, Any

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import Session

from backend.database import Base
from backend.utils.hashing import hash_password, verify_password


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="user", nullable=False)  # user/admin

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # ----------------------
    # Instance helpers
    # ----------------------
    def set_password(self, plaintext: str) -> None:
        """Hash and set the user's password (in-memory). Call `db.commit()` after setting."""
        self.password_hash = hash_password(plaintext)

    def check_password(self, plaintext: str) -> bool:
        """Verify a plaintext password against the stored hash."""
        return verify_password(plaintext, self.password_hash)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize user to a JSON-friendly dict (omit password_hash)."""
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    # ----------------------
    # Class helpers (DB convenience)
    # ----------------------
    @classmethod
    def create(cls, db: Session, username: str, email: str, password: str, role: str = "user") -> "User":
        """Create and persist a new User. Commits the session before returning."""
        user = cls(username=username, email=email, role=role)
        user.set_password(password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @classmethod
    def get_by_username(cls, db: Session, username: str) -> Optional["User"]:
        return db.query(cls).filter(cls.username == username).first()

    @classmethod
    def get_by_email(cls, db: Session, email: str) -> Optional["User"]:
        return db.query(cls).filter(cls.email == email).first()

    @classmethod
    def deactivate(cls, db: Session, user_id: int) -> bool:
        u = db.query(cls).get(user_id)
        if not u:
            return False
        u.role = "disabled"
        db.add(u)
        db.commit()
        return True
