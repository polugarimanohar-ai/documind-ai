import pymupdf

from app.config import MAX_PAGES, MIN_CHARS_PER_PAGE
from app.schemas import PageText


class PDFError(ValueError):
    """Raised when a PDF cannot be processed."""


def extract_pages(data: bytes) -> list[PageText]:
    try:
        doc = pymupdf.open(stream=data, filetype="pdf")
    except Exception as exc:
        raise PDFError("The PDF is corrupted or unreadable.") from exc

    with doc:
        if doc.needs_pass:
            raise PDFError("Password-protected PDFs are not supported.")
        if doc.page_count == 0:
            raise PDFError("The PDF has no pages.")
        if doc.page_count > MAX_PAGES:
            raise PDFError(f"The PDF exceeds the {MAX_PAGES}-page limit.")

        pages = []
        for number, page in enumerate(doc, start=1):
            text = page.get_text().strip()
            pages.append(PageText(
                page_number=number,
                text=text,
                needs_ocr=len(text) < MIN_CHARS_PER_PAGE,
            ))
        return pages
