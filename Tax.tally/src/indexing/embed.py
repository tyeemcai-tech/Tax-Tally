import numpy as np

from src.config import EMBED
from src.llm import ollama


def embed(texts):
    vectors = []
    for i in range(0, len(texts), 16):
        vectors += ollama("/api/embed", {"model": EMBED, "input": texts[i:i + 16]})["embeddings"]
    v = np.array(vectors, dtype=np.float32)
    return v / np.clip(np.linalg.norm(v, axis=1, keepdims=True), 1e-9, None)
