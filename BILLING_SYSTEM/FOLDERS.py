import os

# Define the folder and file structure
structure = {
    "wifi-billing-system": {
        "backend": {
            "__init__.py": "",
            "routers": {
                "__init__.py": "",
                "auth.py": "",
                "payments.py": "",
                "access_control.py": "",
                "users.py": "",
                "admin.py": ""
            },
            "models": {
                "__init__.py": "",
                "user.py": "",
                "payment.py": "",
                "access_session.py": ""
            },
            "services": {
                "__init__.py": "",
                "mpesa.py": "",
                "time_manager.py": "",
                "auth_service.py": ""
            },
            "utils": {
                "__init__.py": "",
                "hashing.py": "",
                "jwt_handler.py": "",
                "helpers.py": ""
            },
            "main.py": "",
            "config.py": "",
            "database.py": ""
        },
        "frontend": {
            "captive_portal": {
                "index.html": "",
                "login.html": "",
                "register.html": "",
                "expired.html": ""
            },
            "admin_dashboard": {
                "dashboard.html": "",
                "css": {},
                "js": {}
            },
            "assets": {
                "css": {},
                "js": {},
                "images": {}
            }
        },
        "wifi_db": {
            "schema.sql": "",
            "wifi.db": ""
        },
        "docs": {
            "api_reference.md": "",
            "system_design.md": "",
            "roadmap.md": ""
        },
        "tests": {
            "__init__.py": "",
            "test_auth.py": "",
            "test_payments.py": "",
            "test_access_control.py": ""
        },
        "README.md": "",
        "requirements.txt": "",
        ".env": ""
    }
}

# Function to build folders and files
def create_structure(base_path, tree):
    for name, content in tree.items():
        path = os.path.join(base_path, name)

        if isinstance(content, dict):
            # Create folder
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            # Create file
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

# Run script
if __name__ == "__main__":
    print("Creating WiFi Billing System project structure...")
    project_root = os.getcwd()
    create_structure(project_root, structure)
    print("Done! Your project structure has been created successfully.")
