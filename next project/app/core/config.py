from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _positive_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        parsed = int(value)
    except ValueError as exc:
        raise ValueError(f"{name} must be a positive integer.") from exc
    if parsed <= 0:
        raise ValueError(f"{name} must be a positive integer.")
    return parsed


@dataclass(frozen=True)
class Settings:
    database_url: str
    max_upload_size: int
    max_pdf_pages: int
    min_required_matches: int
    cors_origins: tuple[str, ...]


settings = Settings(
    database_url=os.getenv("DATABASE_URL", "sqlite:///./recommendations.db"),
    max_upload_size=_positive_int("MAX_UPLOAD_SIZE", 5 * 1024 * 1024),
    max_pdf_pages=_positive_int("MAX_PDF_PAGES", 50),
    min_required_matches=_positive_int("MIN_REQUIRED_MATCHES", 1),
    cors_origins=tuple(
        origin.strip()
        for origin in os.getenv("CORS_ORIGINS", "").split(",")
        if origin.strip()
    ),
)
