from pathlib import PurePath
import logging

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, selectinload

from app.core.config import settings
from app.db.models.project import Project, ProjectSkill
from app.db.models.recommendation import RecommendationItem, RecommendationRun
from app.db.session import get_db
from app.schemas.recommendation import RecommendationResponse, SkillEvidence
from app.services.pdf_service import PDFProcessingError, extract_text
from app.services.recommendation_service import recommend_projects
from app.services.skill_extractor import extract_skills

router = APIRouter()
logger = logging.getLogger(__name__)


def _error(code: str, message: str, status_code: int) -> HTTPException:
    return HTTPException(status_code=status_code, detail={"code": code, "message": message})


@router.post("/recommendations", response_model=RecommendationResponse, tags=["recommendations"])
async def create_recommendations(
    file: UploadFile | None = File(default=None),
    db: Session = Depends(get_db),
) -> RecommendationResponse:
    if file is None:
        raise _error("FILE_REQUIRED", "Choose a PDF resume to continue.", 400)

    filename = PurePath(file.filename or "").name
    if PurePath(filename).suffix.casefold() != ".pdf" or file.content_type != "application/pdf":
        raise _error("UNSUPPORTED_FILE_TYPE", "Please upload a PDF file.", 415)

    try:
        contents = await file.read(settings.max_upload_size + 1)
        if len(contents) > settings.max_upload_size:
            size_limit_mb = settings.max_upload_size / (1024 * 1024)
            raise _error(
                "FILE_TOO_LARGE",
                f"Choose a PDF no larger than {size_limit_mb:g} MB.",
                413,
            )
        if not contents:
            raise _error("EMPTY_FILE", "The uploaded file is empty.", 400)
        if not contents.startswith(b"%PDF-"):
            raise _error("INVALID_PDF", "This file does not appear to be a valid PDF.", 422)

        text = extract_text(contents)
        detected = extract_skills(text)
        if not detected:
            raise _error(
                "NO_SKILLS_DETECTED",
                "No supported skills were found in the resume. Check that the PDF contains selectable text and lists your technical skills.",
                422,
            )

        projects = db.scalars(
            select(Project)
            .where(Project.is_active.is_(True))
            .options(selectinload(Project.skill_links).selectinload(ProjectSkill.skill))
        ).all()
        recommendations = recommend_projects(projects, [skill.name for skill in detected])

        run = RecommendationRun(extracted_skills=[skill.name for skill in detected])
        db.add(run)
        db.flush()
        for recommendation in recommendations:
            db.add(
                RecommendationItem(
                    recommendation_run_id=run.id,
                    project_id=recommendation.project.id if recommendation.project else None,
                    difficulty=recommendation.difficulty,
                    score=recommendation.score,
                    matched_skills=recommendation.matched_skills,
                    missing_skills=recommendation.missing_skills,
                )
            )
        db.commit()
        return RecommendationResponse(
            extracted_skills=[skill.name for skill in detected],
            skill_evidence=[
                SkillEvidence(name=skill.name, evidence=skill.evidence)
                for skill in detected
            ],
            recommendations=recommendations,
            message="Resume processed. Recommendations use only skills detected in the uploaded PDF.",
        )
    except PDFProcessingError as exc:
        raise _error(exc.code, exc.message, exc.status_code) from exc
    except HTTPException:
        raise
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database failure while creating recommendations.")
        raise _error(
            "DATABASE_UNAVAILABLE",
            "Recommendations are temporarily unavailable. Please try again.",
            503,
        ) from exc
    finally:
        await file.close()
