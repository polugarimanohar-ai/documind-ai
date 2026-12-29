import pymupdf
import pytest
from fastapi.testclient import TestClient

from app.config import MAX_FILE_SIZE, MAX_PAGES
from app.main import app

client = TestClient(app)


def make_pdf(text: str = "", pages: int = 1, **save_options) -> bytes:
    doc = pymupdf.open()
    for _ in range(pages):
        page = doc.new_page()
        if text:
            page.insert_text((72, 72), text)
    return doc.tobytes(**save_options)


def upload(data: bytes):
    return client.post("/api/extract", files={"file": ("test.pdf", data, "application/pdf")})


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_home_redirects_to_docs():
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "/docs"


def test_digital_pdf():
    body = upload(make_pdf("Invoice number INV-1001, total 4500")).json()
    assert body["page_count"] == 1
    assert "INV-1001" in body["pages"][0]["text"]
    assert body["needs_ocr"] is False


def test_blank_page_needs_ocr():
    assert upload(make_pdf()).json()["needs_ocr"] is True


@pytest.mark.parametrize("data,status", [
    (b"", 400),
    (b"x" * (MAX_FILE_SIZE + 1), 413),
    (b"hello, not a pdf", 415),
    (b"%PDF-1.7 broken", 422),
])
def test_bad_files(data, status):
    assert upload(data).status_code == status


def test_password_protected():
    data = make_pdf("secret", encryption=pymupdf.PDF_ENCRYPT_AES_256,
                    user_pw="pw", owner_pw="owner")
    assert upload(data).status_code == 422


def test_page_limit():
    assert upload(make_pdf("text", pages=MAX_PAGES + 1)).status_code == 422
