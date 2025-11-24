# backend/utils/settings_checker.py

from typing import List
import json
from backend.core.settings import settings


class SettingsChecker:
    """
    Validates critical application settings at startup.
    Raises descriptive errors if a required setting is missing or invalid.
    """

    REQUIRED_STRINGS: List[str] = [
        "app_name",
        "app_env",
        "database_url",
        "admin_username",
        "admin_email",
        "admin_password",
        "jwt_secret_key",
        "jwt_algorithm"
    ]

    REQUIRED_INTS: List[str] = [
        "app_port",
        "jwt_access_token_expire_minutes"
    ]

    REQUIRED_LISTS: List[str] = [
        "allowed_origins"
    ]

    @staticmethod
    def check():
        # Check string values
        for attr in SettingsChecker.REQUIRED_STRINGS:
            value = getattr(settings, attr, None)
            if not value or not isinstance(value, str):
                raise ValueError(f"Critical setting '{attr}' is missing or invalid.")

        # Check integer values
        for attr in SettingsChecker.REQUIRED_INTS:
            value = getattr(settings, attr, None)
            if value is None or not isinstance(value, int):
                raise ValueError(f"Critical setting '{attr}' is missing or not an integer.")

        # Check list values
        for attr in SettingsChecker.REQUIRED_LISTS:
            value = getattr(settings, attr, None)
            if value is None or not isinstance(value, list):
                raise ValueError(f"Critical setting '{attr}' is missing or not a list.")
            # Auto-parse JSON string if accidentally loaded as string
            if len(value) == 1 and isinstance(value[0], str) and value[0].startswith("["):
                try:
                    parsed = json.loads(value[0])
                    setattr(settings, attr, parsed)
                except Exception:
                    raise ValueError(f"Setting '{attr}' contains invalid JSON: {value[0]}")

        print("[INFO] All critical settings are valid.")


# Run checks at import/startup
SettingsChecker.check()
