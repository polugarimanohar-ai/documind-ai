from pathlib import Path

import httpx
import pytest
from streamlit.testing.v1 import AppTest

from app.schemas import ExtractionResult, PageText
from ui.api_client import ExtractionAPIError, extract_pdf

APP_PATH = str(Path(__file__).resolve().parents[1] / "streamlit_app.py")


def test_dashboard_renders_empty_state():
    app = AppTest.from_file(APP_PATH).run()

    assert not app.exception
    assert any("No PDFs processed" in element.value for element in app.info)
    assert len(app.metric) == 4


def test_dashboard_and_history_render_a_processed_document():
    document = {
        "id": "document-1",
        "filename": "invoice.pdf",
        "processed_at": "2026-12-29T07:00:00+05:30",
        "file_size": 1024,
        "page_count": 1,
        "needs_ocr": False,
        "result": {
            "filename": "invoice.pdf",
            "page_count": 1,
            "needs_ocr": False,
            "pages": [
                {
                    "page_number": 1,
                    "text": "Invoice INV-1001",
                    "needs_ocr": False,
                }
            ],
        },
    }
    app = AppTest.from_file(APP_PATH)
    app.session_state["document_history"] = [document]
    app.run()

    assert not app.exception
    assert len(app.echarts_chart) == 1
    assert app.metric[0].value == "1"
    assert len(app.dataframe) == 1

    app.switch_page("app_pages/history.py").run()

    assert not app.exception
    assert len(app.dataframe) == 1
    assert len(app.download_button) == 2


def test_extract_page_records_successful_upload(monkeypatch):
    def mock_extract_pdf(base_url, filename, content):
        assert filename == "invoice.pdf"
        assert content.startswith(b"%PDF-")
        return ExtractionResult(
            filename=filename,
            page_count=1,
            needs_ocr=False,
            pages=[
                PageText(
                    page_number=1,
                    text="Invoice INV-1001",
                    needs_ocr=False,
                )
            ],
        )

    monkeypatch.setattr("ui.api_client.extract_pdf", mock_extract_pdf)
    app = AppTest.from_file(APP_PATH).run()
    app.switch_page("app_pages/extract.py").run()
    app.file_uploader(key="pdf_upload").upload("invoice.pdf", b"%PDF-1.7 test")
    app.form_submit_button[0].click().run()

    assert not app.exception
    assert app.success
    assert app.session_state.document_history[0]["filename"] == "invoice.pdf"
    assert any("Invoice INV-1001" in element.value for element in app.code)


def test_api_client_surfaces_backend_validation_error(monkeypatch):
    response = httpx.Response(
        415,
        json={"detail": "Only PDF files are supported for now."},
    )
    monkeypatch.setattr("ui.api_client.httpx.post", lambda *args, **kwargs: response)

    with pytest.raises(ExtractionAPIError, match="Only PDF files are supported"):
        extract_pdf("http://127.0.0.1:8000", "document.pdf", b"not a PDF")


def test_api_client_explains_backend_connection_failure(monkeypatch):
    def fail_request(*args, **kwargs):
        raise httpx.ConnectError("connection refused")

    monkeypatch.setattr("ui.api_client.httpx.post", fail_request)

    with pytest.raises(ExtractionAPIError, match="Could not connect"):
        extract_pdf("http://127.0.0.1:8000", "document.pdf", b"%PDF-1.7")
