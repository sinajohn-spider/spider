from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
MAX_BCRYPT_BYTES = 72  # bcrypt limit

def truncate_password(password: str) -> str:
    """Ensure password does not exceed bcrypt byte limit."""
    encoded = password.encode("utf-8")
    if len(encoded) > MAX_BCRYPT_BYTES:
        print(f"[WARNING] Password too long, truncating to {MAX_BCRYPT_BYTES} bytes")
        # Truncate safely to max bytes
        truncated = encoded[:MAX_BCRYPT_BYTES]
        return truncated.decode("utf-8", errors="ignore")
    return password

def hash_password(password: str) -> str:
    safe_password = truncate_password(password)
    return pwd_context.hash(safe_password)

def verify_password(password: str, hashed: str) -> bool:
    safe_password = truncate_password(password)
    return pwd_context.verify(safe_password, hashed)
