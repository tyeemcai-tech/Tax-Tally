import json

from src.config import LLM, PROMPT_VERSION
from src.db import connect


def save(user_id, conversation_id, question, query, hits, reply, error, latency):
    with connect() as con:
        cur = con.execute(
            "INSERT INTO rag_logs (user_id, conversation_id, question, query, chunks, prompt_version,"
            " model, answer, error, latency) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (user_id, conversation_id, question, query, json.dumps(hits), PROMPT_VERSION,
             LLM, reply, error, latency))
        return cur.lastrowid


def feedback(log_id, user_id, value):
    with connect() as con:
        return con.execute("UPDATE rag_logs SET feedback=? WHERE id=? AND user_id=?",
                           (value, log_id, user_id)).rowcount
