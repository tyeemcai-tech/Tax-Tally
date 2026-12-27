from src.config import LLM
from src.llm import ollama


def rewrite(question, history):
    """Turn a follow-up into a question that makes sense on its own."""
    if not history:
        return question
    talk = "\n".join(f"{role}: {text}" for role, text in history)
    reply = ollama("/api/chat", {
        "model": LLM, "stream": False, "think": False, "options": {"temperature": 0},
        "messages": [{"role": "user", "content":
                      "Rewrite the last question so it stands alone. Do not answer it. "
                      f"Return only the question.\n\n{talk}\nLast question: {question}"}],
    })
    return reply["message"]["content"].strip() or question
