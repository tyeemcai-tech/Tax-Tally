"""Full rebuild. Use after changing parsing or chunking code."""
import sys

from src.indexing.sync import sync

if __name__ == "__main__":
    try:
        sync(full=True)
    except RuntimeError as e:
        sys.exit(str(e))
