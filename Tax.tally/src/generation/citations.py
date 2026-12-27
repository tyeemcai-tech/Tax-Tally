def format_sources(hits, full=False):
    lines = ["\n--- Sources retrieved ---"]
    for n, h in enumerate(hits, 1):
        lines.append(f"\n[S{n}] {h['file']} | page {h['page']} | rerank score {h['score']:.3f}")
        lines.append(h["text"] if full else h["text"][:300].replace("\n", " ") + "...")
    return "\n".join(lines)
