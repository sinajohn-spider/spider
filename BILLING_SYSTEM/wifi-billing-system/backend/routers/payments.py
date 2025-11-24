"""
Payments Router
===============

This router handles all payment-related operations in the WiFi Billing System.

Endpoints:
----------
1. POST /payments/  
   - Create a new payment for the logged-in user.
   - Requires: JWT authentication.
   - Body parameters:
     - amount (float): Payment amount
     - method (str): Payment method ('Mpesa', 'Card', 'Cash', etc.)
     - transaction_id (str, optional): Unique transaction identifier
   - Returns: JSON representation of the created payment.

2. GET /payments/  
   - Retrieve all payments of the logged-in user.
   - Requires: JWT authentication.
   - Returns: List of payments in JSON format.

3. GET /payments/{transaction_id}  
   - Retrieve a payment by its transaction ID.
   - Requires: JWT authentication.
   - Returns: JSON representation of the payment.

4. GET /payments/all  
   - Admin only: Retrieve all payments in the system.
   - Requires: JWT authentication with admin privileges.
   - Returns: List of all payments.

Notes:
------
- Payments are associated with users.
- JWT authentication is mandatory for all endpoints.
- Admin-only endpoints are restricted to users with role='admin'.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.database import get_db
from backend.models.payment import Payment
from backend.routers.auth import get_current_user, require_admin
from backend.models.user import User
router = APIRouter(prefix="/payments", tags=["Payments"])
# ----------------------------
# Create Payment        

@router.post("/", response_model=dict)
def create_payment(
    amount: float,
    method: str,
    transaction_id: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new payment for the logged-in user.
    """
    payment = Payment.create(
        db=db,
        user_id=current_user.id,
        amount=amount,
        method=method,
        transaction_id=transaction_id
    )
    return payment.to_dict()

# ----------------------------
# Get User Payments


@router.get("/", response_model=List[dict])
def get_user_payments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all payments of the logged-in user.
    """
    payments = Payment.get_user_payments(db, current_user.id)
    return [payment.to_dict() for payment in payments]

# ----------------------------

@router.get("/{transaction_id}", response_model=dict)
def get_payment_by_transaction_id(
    transaction_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve a payment by its transaction ID.
    """
    payment = db.query(Payment).filter(
        Payment.transaction_id == transaction_id,
        Payment.user_id == current_user.id
    ).first()
    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment not found")
    return payment.to_dict()

# ----------------------------

@router.get("/all", response_model=List[dict])
def get_all_payments(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin)
):
    """
    Admin only: Retrieve all payments in the system.
    """
    payments = Payment.get_all_payments(db)
    return [payment.to_dict() for payment in payments]

