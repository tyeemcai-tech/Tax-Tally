from src.config import PROMPT_VERSION, ROOT

SYSTEM = (ROOT / f"prompts/{PROMPT_VERSION}.txt").read_text(encoding="utf-8").strip()


def build_context(hits):
    return "\n\n".join(f"[S{n}] {h['file']}, page {h['page']}\n{h['text']}"
                       for n, h in enumerate(hits, 1))
