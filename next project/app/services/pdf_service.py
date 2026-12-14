from __future__ import annotations

from dataclasses import dataclass
from io import BytesIO

from pypdf import PdfReader

from app.core.config import settings


@dataclass
class PDFProcessingError(Exception):
    code: str
    message: str
    status_code: int = 422


def extract_text(pdf_bytes: bytes) -> str:
    if not pdf_bytes:
        raise PDFProcessingError("EMPTY_FILE", "The uploaded file is empty.", 400)
    if not pdf_bytes.startswith(b"%PDF-"):
        raise PDFProcessingError(
            "INVALID_PDF",
            "This file does not appear to be a valid PDF. Please choose a readable PDF.",
        )

    try:
        reader = PdfReader(BytesIO(pdf_bytes), strict=False)
        if reader.is_encrypted:
            try:
                unlocked = reader.decrypt("")
            except Exception:
                unlocked = 0
            if not unlocked:
                raise PDFProcessingError(
                    "PDF_PASSWORD_PROTECTED",
                    "This PDF is password-protected. Upload an unlocked PDF instead.",
                )
        if len(reader.pages) > settings.max_pdf_pages:
            raise PDFProcessingError(
                "PDF_PAGE_LIMIT_EXCEEDED",
                f"This PDF has more than the {settings.max_pdf_pages}-page limit.",
                413,
            )
        text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except PDFProcessingError:
        raise
    except Exception as exc:
        raise PDFProcessingError(
            "INVALID_PDF",
            "We could not read this PDF. Please upload a valid, unlocked PDF.",
        ) from exc

    if not text:
        raise PDFProcessingError(
            "PDF_TEXT_NOT_FOUND",
            "We could not extract text from this PDF. If it is scanned, upload a text-based PDF or use an OCR-enabled version.",
        )
    return text
