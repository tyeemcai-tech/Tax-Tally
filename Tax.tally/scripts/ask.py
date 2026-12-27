import argparse
import sys

from src.generation.citations import format_sources
from src.pipeline import run

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Template 001")
    p.add_argument("question")
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--chat", help="conversation name, to remember follow-ups")
    a = p.parse_args()
    try:
        out = run(a.question, conversation_id=a.chat, no_llm=a.no_llm)
    except RuntimeError as e:
        sys.exit(str(e))
    if out["weak"]:
        print("\nWarning: weak matches only. The answer may not be in your documents.")
    if out["answer"]:
        print("\n" + out["answer"])
    print(format_sources(out["sources"], full=a.no_llm))
