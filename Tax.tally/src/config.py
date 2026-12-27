import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
_c = yaml.safe_load((ROOT / "configs/settings.yaml").read_text(encoding="utf-8"))

OLLAMA = os.getenv("OLLAMA_URL", _c["ollama_url"])
LLM = os.getenv("LLM_MODEL", _c["llm_model"])
EMBED = os.getenv("EMBED_MODEL", _c["embed_model"])
RERANK = os.getenv("RERANK_MODEL", _c["rerank_model"])
PROMPT_VERSION, TOP_K = _c["prompt_version"], _c["top_k"]
WEAK_SCORE, HISTORY = _c["weak_score"], _c["history_messages"]

RAW = ROOT / "data/raw"
INDEX = ROOT / "data/index/light_index.json"
DB = ROOT / "data/app.db"
