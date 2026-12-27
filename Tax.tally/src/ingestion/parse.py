import re


def body_text(page):
    """Page text without narrow blocks in the side margins (margin notes)."""
    width = page.rect.width
    ocr = None
    if not page.get_text().strip():       # scanned page: read it with Tesseract
        ocr = page.get_textpage_ocr(language="eng", dpi=300, full=True)
    kept = []
    for x0, _, x1, _, text, _, kind in page.get_text("blocks", sort=True, textpage=ocr):
        margin_note = x1 - x0 < 0.22 * width and (x1 < 0.27 * width or x0 > 0.73 * width)
        if kind == 0 and not margin_note:
            text = re.sub(r"[ \t]+", " ", text)
            kept.append(re.sub(r"(?m)^ | $", "", text).strip())
    return "\n".join(kept)
