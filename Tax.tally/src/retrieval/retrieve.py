from src.config import EMBED, TOP_K
from src.indexing import store
from src.retrieval import filters
from src.retrieval.rerank import rerank
from src.retrieval.search import hybrid_search


def retrieve(question, top_k=TOP_K, user_id="local"):
    data = store.load()
    if not data or not data["chunks"]:
        raise RuntimeError("No index yet. Run: python -m scripts.ingest")
    if data["embed_model"] != EMBED:
        raise RuntimeError("Embedding model changed. Run ingest again.")
    data = filters.apply(data, user_id)
    return rerank(question, data["chunks"], hybrid_search(question, data), top_k)
