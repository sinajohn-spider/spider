"""
Main entry point for the WiFi Billing System FastAPI application.
Handles application setup, database initialization, and router registration.
"""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.database import Base, engine, get_db
from backend.routers import auth, users, payments, access_control, admin as admin_router
from backend.utils.hashing import hash_password
from backend.models.user import User
from backend.core.settings import Settings

# ----------------------
# Logging configuration
# ----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

# ----------------------
# Settings
# ----------------------
settings = Settings()

# ----------------------
# FastAPI instance
# ----------------------
app = FastAPI(
    title="WiFi Billing System",
    description="Backend API for WiFi billing and management system",
    version="1.0.0",
)

# ----------------------
# CORS configuration
# ----------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------
# Routers
# ----------------------
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(payments.router, prefix="/payments", tags=["Payments"])
app.include_router(access_control.router, prefix="/access-control", tags=["Access Control"])
app.include_router(admin_router.router, prefix="/admin", tags=["Admin"])

# ----------------------
# Startup event
# ----------------------
@app.on_event("startup")
def startup_event():
    try:
        # Create all tables
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully.")

        # Pre-populate admin user safely
        db: Session = next(get_db())
        admin_user = db.query(User).filter(User.username == settings.admin_username).first()

        if admin_user:
            logger.info(f"Admin user '{settings.admin_username}' already exists.")
        else:
            hashed_password = hash_password(settings.admin_password)
            new_admin = User(
                username=settings.admin_username,
                email=settings.admin_email,
                password_hash=hashed_password,
                role="admin"
            )
            db.add(new_admin)
            db.commit()
            logger.info(f"Admin user '{settings.admin_username}' created successfully.")

    except IntegrityError as ie:
        db.rollback()
        logger.error(f"Database integrity error: {ie}")
    except Exception as e:
        db.rollback()
        logger.error(f"Error during startup: {e}")
    finally:
        db.close()
