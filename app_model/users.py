"""User registration and login using bcrypt password hashing."""
import bcrypt


def get_user(conn, username):
    """Return a user row by username, or None when it does not exist."""
    return conn.execute(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username.strip(),),
    ).fetchone()


def register_user(conn, username, password):
    """Validate details and save a bcrypt hash; never store a plain password."""
    username = username.strip()
    if not username or len(username) < 3 or len(username) > 30:
        return False, "Username must contain between 3 and 30 characters."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if get_user(conn, username) is not None:
        return False, "That username is already registered."
    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash),
        )
        conn.commit()
    except Exception:
        conn.rollback()
        return False, "The account could not be created. Please try another username."
    return True, "Account created. You can now log in."


def login_user(conn, username, password):
    """Verify a supplied password against its stored bcrypt hash."""
    user = get_user(conn, username)
    if user is None:
        return False, "Incorrect username or password."
    try:
        valid = bcrypt.checkpw(password.encode("utf-8"), user["password_hash"].encode("utf-8"))
    except (ValueError, TypeError):
        valid = False
    if valid:
        return True, "Login successful."
    return False, "Incorrect username or password."
