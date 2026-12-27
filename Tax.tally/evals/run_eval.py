"""Scores retrieval and answers separately. A blank 'expected' means check by hand."""
import csv

from src.config import ROOT
from src.generation.answer import answer
from src.retrieval.retrieve import retrieve

with open(ROOT / "evals/questions.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        hits = retrieve(row["question"])
        reply = answer(row["question"], hits)
        want = row["expected"].lower()
        print("\n" + row["question"])
        if want:
            found = any(want in " ".join(h["text"].split()).lower() for h in hits)
            print(f"  retrieved: {found}   answered: {want in reply.lower()}")
        print("  answer:", reply)
