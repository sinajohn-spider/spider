import requests

BASE_URL = "http://127.0.0.1:8000"

def admin_login():
    payload = {
        "username": "admin",
        "password": "admin"
    }

    # must be form data
    response = requests.post(
        f"{BASE_URL}/auth/login",
        data=payload      # <-- critical
    )

    print("🔐 Logging in as admin...")

    if response.status_code != 200:
        print("❌ Login failed:", response.text)
        return None

    print("✅ Login Successful")
    data = response.json()
    print("Token:", data["access_token"])
    return data["access_token"]


if __name__ == "__main__":
    admin_login()
