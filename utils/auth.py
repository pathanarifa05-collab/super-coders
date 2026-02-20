"""
auth.py - Authentication helpers using JSON database + bcrypt
"""
import bcrypt
import streamlit as st
from datetime import datetime
from utils.db import load_db, save_db, append_record, find_user_by_email
import uuid


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against its hash."""
    return bcrypt.checkpw(password.encode(), hashed.encode())


def register_user(username: str, email: str, password: str) -> tuple[bool, str]:
    """
    Register a new user.
    Returns (success: bool, message: str)
    """
    # Check if email already exists
    existing = find_user_by_email(email)
    if existing:
        return False, "An account with this email already exists."

    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    user = {
        "id": str(uuid.uuid4()),
        "username": username,
        "email": email.lower(),
        "password_hash": hash_password(password),
        "created_at": datetime.now().isoformat(),
        "role": "user"
    }
    append_record("users.json", user)
    return True, "Account created successfully! Please log in."


def login_user(email: str, password: str) -> tuple[bool, str, dict]:
    """
    Authenticate user credentials.
    Returns (success: bool, message: str, user_data: dict)
    """
    user = find_user_by_email(email)
    if not user:
        return False, "No account found with this email.", {}

    if not verify_password(password, user["password_hash"]):
        return False, "Incorrect password. Please try again.", {}

    # Remove sensitive info before storing in session
    safe_user = {k: v for k, v in user.items() if k != "password_hash"}
    return True, "Login successful!", safe_user


def is_authenticated() -> bool:
    """Check if user is authenticated in session state."""
    return st.session_state.get("authenticated", False) and st.session_state.get("user") is not None


def logout():
    """Clear session state to log out."""
    for key in ["authenticated", "user", "page"]:
        if key in st.session_state:
            del st.session_state[key]
    st.session_state["page"] = "login"


def get_current_user() -> dict:
    """Get current logged-in user dict."""
    return st.session_state.get("user", {})
