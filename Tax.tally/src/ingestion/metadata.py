import hashlib
import re


def label_for(path, text):
    number = re.match(r"(\d{1,3}[A-Z]?)\.", text)
    return f"[{path.stem} | Section {number[1]}]" if number else f"[{path.stem}]"


def page_range(first, last):
    return first if first == last else f"{first}-{last}"


def chunk_id(doc, chunk):
    return hashlib.sha1(f"{doc}|{chunk['page']}|{chunk['text']}".encode()).hexdigest()[:12]
