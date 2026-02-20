"""
db.py - JSON flat-file database helpers
"""
import json
import os
from pathlib import Path

DB_DIR = Path(__file__).parent.parent / "database"


def _ensure_file(path: Path, default):
    """Create file with default content if it doesn't exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with open(path, "w") as f:
            json.dump(default, f, indent=2)


def load_db(filename: str):
    """Load a JSON database file. Returns dict or list based on content."""
    path = DB_DIR / filename
    default = [] if filename != "users.json" else []
    _ensure_file(path, default)
    with open(path, "r") as f:
        return json.load(f)


def save_db(filename: str, data):
    """Save data to a JSON database file."""
    path = DB_DIR / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def append_record(filename: str, record: dict):
    """Append a record to a JSON list database."""
    data = load_db(filename)
    if not isinstance(data, list):
        data = []
    data.append(record)
    save_db(filename, data)


def find_user_by_email(email: str):
    """Find a user by email in users.json."""
    users = load_db("users.json")
    for user in users:
        if user.get("email", "").lower() == email.lower():
            return user
    return None


def find_user_by_username(username: str):
    """Find a user by username in users.json."""
    users = load_db("users.json")
    for user in users:
        if user.get("username", "").lower() == username.lower():
            return user
    return None
