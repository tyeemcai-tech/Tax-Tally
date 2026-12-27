import sys

from src.config import RAW
from src.indexing.sync import sync

if __name__ == "__main__":
    try:
        sync(sys.argv[1] if len(sys.argv) > 1 else RAW)
    except RuntimeError as e:
        sys.exit(str(e))
