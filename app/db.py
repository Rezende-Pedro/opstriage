import os
import sqlite3
from pathlib import Path

DB_PATH = os.getenv("DATABASE_URL", "opstriage.db")
SQL_INIT_PATH = Path(__file__).resolve().parent.parent / "sql" / "001_init.sql"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    with get_connection() as conn:
        schema = SQL_INIT_PATH.read_text(encoding="utf-8")
        conn.executescript(schema)