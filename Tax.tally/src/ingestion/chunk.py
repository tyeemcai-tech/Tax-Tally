import re

import pymupdf

from src.ingestion.metadata import label_for, page_range
from src.ingestion.parse import body_text


# A line that opens a section, e.g. "34. Application" or "17A. Tax on..."
SECTION = re.compile(r"(?m)^(?=\d{1,3}[A-Z]?\.\s+[A-Z(\[])")


def window(text, size=1200, overlap=200):
    """Cut long text at the best break available, never starting mid-word."""
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            for sep in ("\n(", ".\n", ". ", "\n", " "):
                cut = text.rfind(sep, start + size // 2, end)
                if cut != -1:
                    end = cut + 1 if sep.startswith(".") else cut
                    break
        yield text[start:end].strip()
        if end >= len(text):
            break
        start = end - overlap
        gap = re.compile(r"\s").search(text, start, end)
        if gap:
            start = gap.end()


def sections(pdf):
    """Yield (text, first_page, last_page), joining sections that cross pages."""
    buffer, first, last = "", 1, 1
    for page_no, page in enumerate(pdf, 1):
        for n, part in enumerate(SECTION.split(body_text(page))):
            if n and buffer.strip():          # a new section starts here
                yield buffer.strip(), first, last
                buffer = ""
            if part.strip():
                if not buffer:
                    first = page_no
                buffer += part.strip() + "\n"
                last = page_no
    if buffer.strip():
        yield buffer.strip(), first, last


def chunk_pdf(path):
    with pymupdf.open(path) as pdf:
        for text, first, last in sections(pdf):
            label, page = label_for(path, text), page_range(first, last)
            for piece in window(text):
                if re.search(r"\.{6,}", piece):   # dotted leaders: contents page
                    continue
                yield {"file": path.name, "page": page, "text": f"{label}\n{piece}"}
