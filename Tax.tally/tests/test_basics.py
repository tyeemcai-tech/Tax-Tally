from src.ingestion.chunk import window
from src.retrieval.search import tokens


def test_window_keeps_chunks_small():
    assert all(len(p) <= 1200 for p in window("word " * 1000))


def test_tokens_join_thousands():
    assert "5000000" in tokens("KSh 5,000,000")
