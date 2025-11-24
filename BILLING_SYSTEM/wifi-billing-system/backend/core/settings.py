from pydantic_settings import BaseSettings
from typing import List
import json

class Settings(BaseSettings):
    # ----- App -----
    app_name: str = "WiFi Billing System"
    app_env: str = "development"
    app_debug: bool = True
    app_host: str = "127.0.0.1"
    app_port: int = 8000

    # ----- Database -----
    database_url: str = "sqlite:///./wifi_db/wifi.db"

    # ----- Admin -----
    admin_username: str = "admin"
    admin_email: str = "admin@example.com"
    admin_password: str = "admin123"

    # ----- JWT -----
    jwt_secret_key: str = "your_super_secret_key_here"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 60

    # ----- Optional Services -----
    mpesa_consumer_key: str = ""
    mpesa_consumer_secret: str = ""
    mpesa_env: str = ""

    # ----- CORS -----
    allowed_origins: List[str] = []

    class Config:
        env_file = ".env"
        extra = "ignore"

    def __init__(self, **values):
        # Convert ALLOWED_ORIGINS JSON string to list if provided via .env
        env_origins = values.pop("ALLOWED_ORIGINS", None)
        if env_origins:
            try:
                values["allowed_origins"] = json.loads(env_origins)
            except Exception:
                values["allowed_origins"] = []
        super().__init__(**values)

settings = Settings()
