# Resume-Based Project Recommendation System

A privacy-conscious portfolio app that reads a text-based PDF resume, identifies only explicitly stated technical skills, and recommends one beginner, intermediate, and advanced project. Each match includes the skills found, additional skills to learn, a transparent score, and suggested milestones.

## Features

- PDF-only upload with server-side content, size, encryption, readability, and page-count checks.
- Alias-aware skill matching with evidence; skills are never inferred from context.
- SQLAlchemy project catalogue and recommendation history, seeded at startup.
- Deterministic, explainable recommendations using required and optional skill overlap.
- Responsive HTML/CSS interface and versioned FastAPI endpoints.
- SQLite by default; configure a PostgreSQL SQLAlchemy URL for deployment.

## Requirements

- Python 3.10 or newer
- pip

## Run locally

From this directory:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Interactive API documentation is at `/docs`; ReDoc is at `/redoc`. The database schema and project catalogue are initialized automatically on application startup.

To run tests:

```powershell
python -m pytest
```

`DATABASE_URL`, `MAX_UPLOAD_SIZE` (bytes), `MAX_PDF_PAGES`, and `MIN_REQUIRED_MATCHES` can be set in the environment. The defaults are SQLite, 5 MiB, 50 pages, and one matching required skill. For PostgreSQL, install a compatible SQLAlchemy driver and set a URL such as `postgresql+psycopg://user:password@host/database`; keep credentials outside source control. Set `CORS_ORIGINS` to a comma-separated allowlist only when the frontend is hosted separately.

## API

- `GET /api/v1/health` checks the API and database connection.
- `GET /api/v1/config` returns the public upload-size limit used by the interface.
- `POST /api/v1/recommendations` accepts a `multipart/form-data` field named `file` and returns extracted skills, evidence, and one recommendation slot per difficulty.

Errors use a consistent `detail` object with a machine-readable `code` and user-facing `message`. A level without a meaningful match returns an empty project slot rather than an invented recommendation.

## Recommendation method

For each active catalogue project, required matches must meet the configured minimum. The score is:

`0.8 × (matched required / total required) + 0.2 × (matched optional / total optional)`

When a project has no optional skills, its optional contribution is zero. Ties are resolved by project title and then ID. Missing core and optional skills are reported separately; neither is represented as a skill the resume holder already has.

## Privacy and limitations

The uploaded PDF and extracted resume text are processed in memory and are not written to disk or logged. A recommendation-history record stores canonical extracted skill names and selected project/match snapshots, but not the PDF, its filename, or resume text. SQLite stores this history in the local database; remove that database if you want to erase local history.

Scanned/image-only PDFs require OCR and are not supported. Skill extraction is dictionary-based, does not assess proficiency or experience, and may miss unsupported wording. The project score is a heuristic, not a measure of candidate ability. Do not upload documents you are not authorized to share.

## Project layout

```text
app/       FastAPI routes, configuration, SQLAlchemy models, services, and seed data
frontend/  Accessible upload and results pages, CSS, and lightweight JavaScript
tests/     PDF, skill-matching, recommendation, and API tests
```

## Deployment

Publishing source code to GitHub does not host the application. For a public deployment, use PostgreSQL, configure environment variables and a narrow CORS allowlist, enforce an appropriate upload limit, and use an HTTPS-enabled hosting provider. Add deployment-specific protections such as rate limiting before exposing the upload endpoint to significant public traffic.
