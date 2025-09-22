# db.py
import sqlite3
import pathlib
from datetime import datetime

DB_PATH = pathlib.Path("data/app.db")
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

SCHEMA = {
    "messages": (
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            contact TEXT,
            category TEXT,
            message TEXT,
            created_at TEXT
        );
        """
    ),
    "photos": (
        """
        CREATE TABLE IF NOT EXISTS photos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            caption TEXT,
            filename TEXT,
            created_at TEXT
        );
        """
    ),
    "photo_likes": (
        """
        CREATE TABLE IF NOT EXISTS photo_likes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            photo_id INTEGER NOT NULL,
            user_name TEXT NOT NULL,
            created_at TEXT,
            UNIQUE(photo_id, user_name)
        );
        """
    ),
    "photo_comments": (
        """
        CREATE TABLE IF NOT EXISTS photo_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            photo_id INTEGER NOT NULL,
            user_name TEXT NOT NULL,
            comment TEXT NOT NULL,
            created_at TEXT
        );
        """
    ),
}


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        cur = conn.cursor()
        for sql in SCHEMA.values():
            cur.execute(sql)
        conn.commit()


def add_message(name: str, contact: str, category: str, message: str):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO messages(name, contact, category, message, created_at) VALUES (?,?,?,?,?)",
            (name, contact, category, message, datetime.utcnow().isoformat()),
        )
        conn.commit()


def list_messages(limit: int = 200):
    with get_conn() as conn:
        cur = conn.execute("SELECT * FROM messages ORDER BY id DESC LIMIT ?", (limit,))
        return [dict(r) for r in cur.fetchall()]


def add_photo(name: str, caption: str, filename: str):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO photos(name, caption, filename, created_at) VALUES (?,?,?,?)",
            (name, caption, filename, datetime.utcnow().isoformat()),
        )
        conn.commit()


def list_photos(limit: int = 100):
    with get_conn() as conn:
        cur = conn.execute("SELECT * FROM photos ORDER BY id DESC LIMIT ?", (limit,))
        return [dict(r) for r in cur.fetchall()]

# --- Likes & Comments ---

def like_photo(photo_id: int, user_name: str) -> bool:
    """Returns True if a new like was recorded, False if user had already liked."""
    with get_conn() as conn:
        try:
            conn.execute(
                "INSERT INTO photo_likes(photo_id, user_name, created_at) VALUES (?,?,?)",
                (photo_id, user_name, datetime.utcnow().isoformat()),
            )
            conn.commit()
            return True
        except Exception:
            return False

def unlike_photo(photo_id: int, user_name: str) -> None:
    with get_conn() as conn:
        conn.execute("DELETE FROM photo_likes WHERE photo_id=? AND user_name=?", (photo_id, user_name))
        conn.commit()

def has_liked(photo_id: int, user_name: str) -> bool:
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT 1 FROM photo_likes WHERE photo_id=? AND user_name=? LIMIT 1",
            (photo_id, user_name),
        )
        return cur.fetchone() is not None

def like_count(photo_id: int) -> int:
    with get_conn() as conn:
        cur = conn.execute("SELECT COUNT(*) c FROM photo_likes WHERE photo_id=?", (photo_id,))
        return cur.fetchone()[0]

def add_comment(photo_id: int, user_name: str, comment: str):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO photo_comments(photo_id, user_name, comment, created_at) VALUES (?,?,?,?)",
            (photo_id, user_name, comment, datetime.utcnow().isoformat()),
        )
        conn.commit()

def list_comments(photo_id: int, limit: int = 20):
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT user_name, comment, created_at FROM photo_comments WHERE photo_id=? ORDER BY id DESC LIMIT ?",
            (photo_id, limit),
        )
        return [dict(r) for r in cur.fetchall()]