from src.config import HISTORY
from src.db import connect


def load(user_id, conversation_id):
    with connect() as con:
        rows = con.execute("SELECT role, text FROM messages WHERE user_id=? AND conversation_id=? "
                           "ORDER BY id DESC LIMIT ?", (user_id, conversation_id, HISTORY))
        return rows.fetchall()[::-1]


def save(user_id, conversation_id, question, reply):
    with connect() as con:
        con.executemany("INSERT INTO messages (user_id, conversation_id, role, text) VALUES (?,?,?,?)",
                        [(user_id, conversation_id, "user", question),
                         (user_id, conversation_id, "assistant", reply)])


def delete(user_id):
    """Removes a user's messages and their logs."""
    with connect() as con:
        con.execute("DELETE FROM messages WHERE user_id=?", (user_id,))
        con.execute("DELETE FROM rag_logs WHERE user_id=?", (user_id,))
