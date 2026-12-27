from src.config import LLM
from src.generation.prompt import SYSTEM, build_context
from src.llm import ollama


def answer(question, hits):
    context = build_context(hits)
    reply = ollama("/api/chat", {
        "model": LLM, "stream": False, "think": False,
        "options": {"temperature": 0, "num_ctx": 8192},
        "messages": [{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": f"{context}\n\nQuestion: {question}"}],
    })
    return reply["message"]["content"].strip()
