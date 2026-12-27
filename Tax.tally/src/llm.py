import requests

from src.config import OLLAMA


def ollama(path, payload):
    try:
        r = requests.post(OLLAMA + path, json=payload, timeout=600)
        r.raise_for_status()
    except requests.RequestException as e:
        raise RuntimeError(f"Ollama error: {e}\nIs Ollama running, and is the model pulled?") from e
    return r.json()
