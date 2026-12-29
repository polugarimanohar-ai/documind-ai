from pydantic import BaseModel


class PageText(BaseModel):
    page_number: int
    text: str
    needs_ocr: bool


class ExtractionResult(BaseModel):
    filename: str
    page_count: int
    needs_ocr: bool
    pages: list[PageText]
