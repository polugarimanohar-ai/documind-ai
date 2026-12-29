from datetime import datetime
from uuid import uuid4

from app.schemas import ExtractionResult


def build_document_record(
    filename: str,
    content: bytes,
    result: ExtractionResult,
) -> dict:
    return {
        "id": uuid4().hex,
        "filename": filename,
        "processed_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "file_size": len(content),
        "page_count": result.page_count,
        "needs_ocr": result.needs_ocr,
        "result": result.model_dump(mode="json"),
    }


def text_export(result: dict) -> str:
    return "\n\n".join(
        f"--- Page {page['page_number']} ---\n{page['text']}"
        for page in result["pages"]
    )
