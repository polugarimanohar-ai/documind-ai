import httpx
from pydantic import ValidationError

from app.schemas import ExtractionResult


class ExtractionAPIError(RuntimeError):
    """Raised when the extraction API cannot return a valid result."""


def extract_pdf(
    base_url: str,
    filename: str,
    content: bytes,
) -> ExtractionResult:
    try:
        response = httpx.post(
            f"{base_url.rstrip('/')}/api/extract",
            files={"file": (filename, content, "application/pdf")},
            timeout=120.0,
        )
    except httpx.RequestError as exc:
        raise ExtractionAPIError(
            "Could not connect to the DocuMind API. Start the FastAPI server "
            "and check DOCUMIND_API_URL."
        ) from exc

    if not response.is_success:
        try:
            body = response.json()
        except ValueError:
            body = {}

        detail = body.get("detail") if isinstance(body, dict) else None
        if isinstance(detail, str):
            message = detail
        else:
            message = f"The DocuMind API returned HTTP {response.status_code}."
        raise ExtractionAPIError(message)

    try:
        payload = response.json()
    except ValueError as exc:
        raise ExtractionAPIError(
            "The DocuMind API returned an invalid JSON response."
        ) from exc

    try:
        return ExtractionResult.model_validate(payload)
    except ValidationError as exc:
        raise ExtractionAPIError(
            "The DocuMind API response did not match the expected format."
        ) from exc
