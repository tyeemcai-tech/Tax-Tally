"""Add, update and delete: only new or changed files are chunked and embedded."""
from pathlib import Path

from src.config import EMBED, RAW
from src.indexing import registry, store
from src.indexing.embed import embed
from src.ingestion.chunk import chunk_pdf
from src.ingestion.metadata import chunk_id


def sync(folder=RAW, full=False):
    root = Path(folder)
    if not root.exists():
        raise RuntimeError(f"Not found: {root}")
    files = [root] if root.is_file() else sorted(
        p for p in root.rglob("*") if p.suffix.lower() == ".pdf")
    data = store.load()
    known = registry.load()
    if full or not data or data["embed_model"] != EMBED:
        data, known = {"chunks": [], "vectors": []}, {}

    old = {}
    for chunk, vector in zip(data["chunks"], data["vectors"]):
        old.setdefault(chunk["doc"], []).append((chunk, vector))

    chunks, vectors, rows = [], [], []
    for path in files:
        doc = path.name if root.is_file() else path.relative_to(root).as_posix()
        digest = registry.file_hash(path)
        if known.get(doc) == digest:
            pairs = old.get(doc, [])
            state = "unchanged"
        else:
            new = [dict(c, doc=doc) for c in chunk_pdf(path)]
            for c in new:
                c["id"] = chunk_id(doc, c)
            pairs = list(zip(new, embed([c["text"] for c in new]).tolist())) if new else []
            state = "updated" if doc in known else "added"
        chunks += [c for c, _ in pairs]
        vectors += [v for _, v in pairs]
        rows.append((doc, digest, len(pairs)))
        print(f"{doc}: {len(pairs)} chunks ({state})" + ("" if pairs else "  no text found"))

    for doc in set(known) - {r[0] for r in rows}:
        print(f"{doc}: removed")
    store.save(chunks, vectors)
    registry.replace(rows)
    print(f"Index has {len(chunks)} chunks from {len(rows)} file(s).")
