import hashlib

from src.db import connect


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load():
    with connect() as con:
        return dict(con.execute("SELECT doc, hash FROM documents"))


def replace(rows):
    """rows: (doc, hash, chunk_count) for every document now in the index."""
    with connect() as con:
        con.execute("DELETE FROM documents")
        con.executemany("INSERT INTO documents (doc, hash, chunks) VALUES (?, ?, ?)", rows)
