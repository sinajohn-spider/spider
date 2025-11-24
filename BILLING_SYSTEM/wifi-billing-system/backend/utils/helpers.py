import string
import random
from datetime import datetime, timedelta
from typing import Any, Dict, Optional
from sqlalchemy.orm import Session
from backend.models.user import User

def create_response(status: bool, message: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Standardize API responses.

    Args:
        status (bool): True for success, False for failure
        message (str): Descriptive message
        data (Optional[Dict[str, Any]]): Optional payload data

    Returns:
        dict: Standardized response dictionary
    """
    return {
        "status": status,
        "message": message,
        "data": data or {}
    }

def generate_random_string(length: int = 12, charset: str = string.ascii_letters + string.digits) -> str:
    """
    Generate a random alphanumeric string.

    Args:
        length (int): Length of the string
        charset (str): Characters to use

    Returns:
        str: Randomly generated string
    """
    return ''.join(random.choice(charset) for _ in range(length))

def utc_now() -> datetime:
    """
    Return the current UTC time.

    Returns:
        datetime: Current UTC datetime
    """
    return datetime.utcnow()

def add_minutes_to_utc(minutes: int) -> datetime:
    """
    Add minutes to the current UTC time.

    Args:
        minutes (int): Number of minutes to add

    Returns:
        datetime: Resulting UTC datetime
    """
    return utc_now() + timedelta(minutes=minutes)

def validate_email(email: str) -> bool:
    """
    Basic validation for email format.

    Args:
        email (str): Email string to validate

    Returns:
        bool: True if valid format, False otherwise
    """
    import re
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))


def validate_mac_address(mac: str) -> bool:
    """
    Basic validation for MAC address format.

    Args:
        mac (str): MAC address string to validate
    Returns:
        bool: True if valid format, False otherwise 
    """
    import re
    pattern = r"^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$"
    return bool(re.match(pattern, mac))

def validate_ip_address(ip: str) -> bool:
    """
    Basic validation for IPv4 address format.

    Args:
        ip (str): IP address string to validate
    Returns:
        bool: True if valid format, False otherwise     
    """ 
    import re
    pattern = r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$"
    return bool(re.match(pattern, ip))

def calculate_expiration_date(days: int) -> datetime:
    """
    Calculate expiration date by adding days to current UTC time.

    Args:
        days (int): Number of days to add

    Returns:
        datetime: Expiration datetime
    """
    return utc_now() + timedelta(days=days)
def format_duration(seconds: int) -> str:
    """Format duration from seconds to HH:MM:SS string.     
    Args:
        seconds (int): Duration in seconds
    Returns:
        str: Formatted duration string
    """
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02}:{minutes:02}:{secs:02}"

def parse_duration(duration_str: str) -> int:
    """Parse duration string in HH:MM:SS format to total seconds.
    Args:
        duration_str (str): Duration string
    Returns:
        int: Total duration in seconds
    """
    hours, minutes, seconds = map(int, duration_str.split(":"))
    return hours * 3600 + minutes * 60 + seconds

def chunk_list(data_list: list, chunk_size: int) -> list:
    """Split a list into smaller chunks.
    Args:
        data_list (list): Original list
        chunk_size (int): Size of each chunk
    Returns:
        list: List of chunks
    """
    return [data_list[i:i + chunk_size] for i in range(0, len(data_list), chunk_size)]

def get_user_by_username_or_email(db: Session, username_or_email: str) -> Optional[User]:
    """
    Fetch a User from the database by username or email.

    Args:
        db (Session): SQLAlchemy database session
        username_or_email (str): The username or email to search for

    Returns:
        User or None: Returns a User object if found, otherwise None
    """
    return db.query(User).filter(
        (User.username == username_or_email) | (User.email == username_or_email)
    ).first()
