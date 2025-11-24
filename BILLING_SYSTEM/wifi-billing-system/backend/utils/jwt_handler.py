import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

import jwt
from jwt import PyJWTError
from datetime import datetime, timedelta
from backend.config import settings

# Load secret key and algorithm from environment variables
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "supersecretkey")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))  # default 1 hour


# ----------------------------
# Token Creation
# ----------------------------
def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token.
    :param data: payload dictionary (e.g., {"user_id": 1, "role": "admin"})
    :param expires_delta: timedelta for expiration; default is ACCESS_TOKEN_EXPIRE_MINUTES
    :return: JWT token as string
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


# ----------------------------
# Token Decoding / Verification
# ----------------------------
def decode_access_token(token: str) -> Dict[str, Any]:
    """
    Decode a JWT token and verify its validity.
    :param token: JWT token string
    :return: payload dictionary
    :raises jwt.PyJWTError: if token is invalid or expired
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except PyJWTError as e:
        raise ValueError("Invalid or expired token") from e


# ----------------------------
# Helper: Extract user_id or role
# ----------------------------
def get_user_id_from_token(token: str) -> int:
    payload = decode_access_token(token)
    return payload.get("user_id")


def get_user_role_from_token(token: str) -> str:
    payload = decode_access_token(token)
    return payload.get("role")



SECRET_KEY = settings.jwt_secret_key
ALGORITHM = settings.jwt_algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.jwt_access_token_expire_minutes

def encode_jwt_token(data: dict, expires_delta: int = ACCESS_TOKEN_EXPIRE_MINUTES) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_delta)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

def decode_jwt_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token expired")
    except jwt.InvalidTokenError:
        raise Exception("Invalid token")
