from functools import lru_cache

from src.config import RERANK


@lru_cache(maxsize=1)
def model():                         # loaded once, not on every question
    from sentence_transformers import CrossEncoder
    return CrossEncoder(RERANK)


def rerank(question, chunks, candidates, top_k):
    scores = model().predict([(question, chunks[i]["text"]) for i in candidates])
    best = sorted(zip(candidates, scores), key=lambda x: -x[1])[:top_k]
    return [dict(chunks[i], score=float(s)) for i, s in best]
