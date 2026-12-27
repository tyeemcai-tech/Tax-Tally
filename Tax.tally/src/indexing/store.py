import json
import os

from src.config import EMBED, INDEX


def load():
    if not INDEX.exists():
        return None
    return json.loads(INDEX.read_text(encoding="utf-8"))


def save(chunks, vectors):
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    temp = INDEX.with_suffix(".tmp")
    temp.write_text(json.dumps({"embed_model": EMBED, "chunks": chunks,
                                "vectors": vectors}), encoding="utf-8")
    os.replace(temp, INDEX)      # a crash never leaves half an index
