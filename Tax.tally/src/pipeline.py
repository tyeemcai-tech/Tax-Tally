"""One question, start to finish."""
import time

from src.config import WEAK_SCORE
from src.generation.answer import answer
from src.memory import history
from src.observability import logger
from src.query.rewrite import rewrite
from src.retrieval.retrieve import retrieve


def run(question, user_id="local", conversation_id=None, no_llm=False):
    start = time.time()
    query, hits, reply, error = question, [], None, None
    try:
        past = history.load(user_id, conversation_id) if conversation_id else []
        query = question if no_llm else rewrite(question, past)
        hits = retrieve(query, user_id=user_id)
        if not no_llm:
            reply = answer(query, hits)
        if conversation_id and reply:
            history.save(user_id, conversation_id, question, reply)
    except Exception as e:
        error = f"{type(e).__name__}: {e}"
        raise
    finally:
        log_id = logger.save(user_id, conversation_id, question, query, hits, reply,
                             error, time.time() - start)
    weak = not hits or hits[0]["score"] < WEAK_SCORE
    return {"answer": reply, "sources": hits, "weak": weak, "log_id": log_id}
