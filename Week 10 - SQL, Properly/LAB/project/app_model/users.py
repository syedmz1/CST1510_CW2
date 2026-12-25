"""
users.py - Week 10: user registration and login backed by SQLite.

The bcrypt hashing functions are carried forward from Week 9.
"""

import sqlite3
from pathlib import Path

import bcrypt


def generate_hash(password):
    """Return a bcrypt password hash as text."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """Return True when the supplied password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def add_user(conn, username, password_hash, role="user"):
    """Insert one user; the database rejects duplicate usernames."""
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )
    conn.commit()


def get_user(conn, username):
    """Return (id, username, password_hash, role), or None."""
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cur.fetchone()


def get_all_users(conn):
    """Return all users."""
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    return cur.fetchall()


def update_role(conn, username, new_role):
    """Update one user's role."""
    cur = conn.cursor()
    cur.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()
    return cur.rowcount


def delete_user(conn, username):
    """Delete one user by username."""
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()
    return cur.rowcount


def register_user(conn, username, password):
    """Register a user and return (success, message)."""
    username = username.strip()
    if not username or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    try:
        add_user(conn, username, generate_hash(password))
    except sqlite3.IntegrityError:
        return False, "That username is already taken."
    return True, "Registered. You can log in now."


def login_user(conn, username, password):
    """Check credentials and return (success, message)."""
    user = get_user(conn, username.strip())
    if user is not None and is_valid_hash(password, user[2]):
        return True, "Welcome back!"
    return False, "Wrong username or password."


def migrate_users_file(conn, path):
    """Copy Week 9 username/hash lines into SQLite; skip existing users."""
    path = Path(path)
    if not path.exists():
        return 0
    added = 0
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or "," not in line:
                continue
            name, password_hash = line.split(",", 1)
            name = name.strip()
            if name and password_hash and get_user(conn, name) is None:
                add_user(conn, name, password_hash)
                added += 1
    return added
