
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "fantasy_cricket.db"


def get_connection():
    """Create and return a database connection."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
