import sqlite3

from werkzeug.security import check_password_hash, generate_password_hash

from app.core.database import db_conn


def register_user(full_name, email, phone, password, allergies="", role="Customer"):
    conn = db_conn.get_connection()
    try:
        conn.execute(
            "INSERT INTO users (full_name, email, phone, password_hash, role, allergies) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (full_name, email, phone, generate_password_hash(password), role, allergies),
        )
        conn.commit()
        return True, "Account created successfully."
    except sqlite3.IntegrityError:
        return False, "This email is already registered."
    finally:
        conn.close()


def authenticate_user(email, password, expected_role=None):
    conn = db_conn.get_connection()
    user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    conn.close()

    if not user or not user["is_active"] or not check_password_hash(user["password_hash"], password):
        return None, "Wrong email or password."
    if expected_role and user["role"].lower() != expected_role.lower():
        return None, "Role mismatch for this login portal."
    return dict(user), "Login successful."
