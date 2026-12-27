"""Local use only: there is no login, so anyone who can reach it can claim any user_id."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.observability import logger
from src.pipeline import run

app = FastAPI(title="Template 001")


class Ask(BaseModel):
    question: str
    user_id: str = "local"
    conversation_id: str | None = None


class Feedback(BaseModel):
    log_id: int
    user_id: str = "local"
    value: int


@app.post("/ask")
def ask(body: Ask):
    try:
        return run(body.question, body.user_id, body.conversation_id)
    except RuntimeError as e:
        raise HTTPException(503, str(e))


@app.post("/feedback")
def rate(body: Feedback):
    if not logger.feedback(body.log_id, body.user_id, body.value):
        raise HTTPException(404, "No such log")
    return {"saved": True}
