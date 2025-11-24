from typing import Optional, Dict, Any
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship, Session

from backend.database import Base
from backend.models.user import User


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(Float, nullable=False)
    method = Column(String, nullable=False)  # e.g., 'Mpesa', 'Card', 'Cash'
    status = Column(String, default="pending")  # pending, completed, failed
    transaction_id = Column(String, unique=True, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationship to User
    user = relationship("User", backref="payments")

    # ----------------------
    # Instance helpers
    # ----------------------
    def to_dict(self) -> Dict[str, Any]:
        """Serialize payment to a JSON-friendly dict."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "username": self.user.username if self.user else None,
            "amount": self.amount,
            "method": self.method,
            "status": self.status,
            "transaction_id": self.transaction_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    # ----------------------
    # Class helpers (DB convenience)
    # ----------------------
    @classmethod
    def create(
        cls, 
        db: Session, 
        user_id: int, 
        amount: float, 
        method: str, 
        status: str = "pending", 
        transaction_id: Optional[str] = None
    ) -> "Payment":
        """Create and persist a new Payment."""
        payment = cls(
            user_id=user_id,
            amount=amount,
            method=method,
            status=status,
            transaction_id=transaction_id
        )
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    @classmethod
    def get_by_transaction_id(cls, db: Session, transaction_id: str) -> Optional["Payment"]:
        return db.query(cls).filter(cls.transaction_id == transaction_id).first()

    @classmethod
    def get_user_payments(cls, db: Session, user_id: int) -> list["Payment"]:
        return db.query(cls).filter(cls.user_id == user_id).all()

    @classmethod
    def get_all_payments(cls, db: Session) -> list["Payment"]:
        return db.query(cls).all()