
import os

# Main project folders
folders = [
    "dataset/raw",
    "dataset/processed",
    "models",
    "capture",
    "detection",
    "database",
    "alerts",
    "reports",
    "templates",
    "static/css",
    "static/js",
    "static/images"
]

# Main project files
files = [
    "app.py",
    "config.py",
    "requirements.txt",
    "README.md"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"[CREATED] Folder: {folder}")

# Create empty files without overwriting existing files
for file in files:
    if not os.path.exists(file):
        with open(file, "w") as f:
            pass
        print(f"[CREATED] File: {file}")
    else:
        print(f"[EXISTS] File: {file}")

print("\nNetSentinel AI project structure created successfully!")
