from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import RedirectResponse

from app.config import MAX_FILE_SIZE
from app.schemas import ExtractionResult
from app.services.pdf_extractor import PDFError, extract_pages

app = FastAPI(title="DocuMind AI", version="0.1.0")


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/docs")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/extract", response_model=ExtractionResult)
def extract(file: UploadFile = File(...)):
    data = file.file.read(MAX_FILE_SIZE + 1)
    if not data:
        raise HTTPException(400, "The file is empty.")
    if len(data) > MAX_FILE_SIZE:
        raise HTTPException(413, "The file is larger than 10 MB.")
    if not data.startswith(b"%PDF-"):
        raise HTTPException(415, "Only PDF files are supported for now.")

    try:
        pages = extract_pages(data)
    except PDFError as exc:
        raise HTTPException(422, str(exc)) from exc

    return ExtractionResult(
        filename=file.filename or "document.pdf",
        page_count=len(pages),
        needs_ocr=any(p.needs_ocr for p in pages),
        pages=pages,
    )
