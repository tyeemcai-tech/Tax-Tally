import re

import numpy as np

from src.config import EMBED
from src.indexing.embed import embed

# Qwen3 embedding models expect an instruction on the query, not on the documents
QUERY_PREFIX = ("Instruct: Given a question, retrieve passages that answer it\nQuery: "
                if "qwen3-embedding" in EMBED else "")


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower().replace(",", ""))


def hybrid_search(question, data, limit=20):
    from rank_bm25 import BM25Okapi

    chunks = data["chunks"]
    dense = np.argsort(-(np.array(data["vectors"]) @ embed([QUERY_PREFIX + question])[0]))[:limit]
    scores = BM25Okapi([tokens(c["text"]) or ["_"] for c in chunks]).get_scores(tokens(question))
    sparse = [i for i in np.argsort(-scores)[:limit] if scores[i] != 0]

    # Reciprocal rank fusion of meaning search and keyword search
    fused = {}
    for ranking in (dense, sparse):
        for rank, i in enumerate(ranking):
            fused[int(i)] = fused.get(int(i), 0) + 1 / (60 + rank)
    candidates = sorted(fused, key=fused.get, reverse=True)[:limit]
    return candidates
