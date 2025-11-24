from pydantic_settings import BaseSettings
from typing import List
import json

class Settings(BaseSettings):
    # ----- App -----
    app_name: str
    app_env: str
    app_debug: bool
    app_host: str
    app_port: int

    # ----- Database -----
    database_url: str

    # ----- Admin -----
    admin_username: str
    admin_email: str
    admin_password: str

    # ----- JWT -----
    jwt_secret_key: str
    jwt_algorithm: str
    jwt_access_token_expire_minutes: int

    # ----- Optional Services -----
    mpesa_consumer_key: str = ""
    mpesa_consumer_secret: str = ""
    mpesa_env: str = ""

    # ----- CORS -----
    allowed_origins: List[str] = []

    class Config:
        env_file = ".env"
        extra = "ignore"
        env_prefix = ""  # no prefix
        case_sensitive = False  # match uppercase env vars

    def __init__(self, **values):
        # Load ALLOWED_ORIGINS from JSON string if present
        if "ALLOWED_ORIGINS" in values:
            try:
                values["allowed_origins"] = json.loads(values.pop("ALLOWED_ORIGINS"))
            except Exception:
                values["allowed_origins"] = []
        super().__init__(**values)

# Instantiate settings
settings = Settings()
