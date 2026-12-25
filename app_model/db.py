"""SQLite connection management."""
from pathlib import Path
import sqlite3

PROJECT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_DB = PROJECT_DIR / "DATA" / "app.db"


def connect_database(db_path=None):
    """Open SQLite, enable foreign keys and return the connection."""
    path = Path(db_path) if db_path is not None else DEFAULT_DB
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
