import sqlite3
from contextlib import contextmanager

from src.config import DB

SCHEMA = """
CREATE TABLE IF NOT EXISTS documents (doc TEXT PRIMARY KEY, hash TEXT, chunks INTEGER,
    updated TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, user_id TEXT, conversation_id TEXT,
    role TEXT, text TEXT, time TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS rag_logs (id INTEGER PRIMARY KEY, user_id TEXT, conversation_id TEXT,
    question TEXT, query TEXT, chunks TEXT, prompt_version TEXT, model TEXT, answer TEXT,
    error TEXT, latency REAL, feedback INTEGER, time TEXT DEFAULT CURRENT_TIMESTAMP);
"""


@contextmanager
def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    try:
        con.executescript(SCHEMA)
        with con:
            yield con
    finally:
        con.close()
