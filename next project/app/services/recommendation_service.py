from __future__ import annotations

from collections.abc import Iterable

from app.core.config import settings
from app.db.models.project import Project
from app.schemas.project import ProjectResponse
from app.schemas.recommendation import Recommendation

DIFFICULTIES = ("beginner", "intermediate", "advanced")
REQUIRED_WEIGHT = 0.8
OPTIONAL_WEIGHT = 0.2


def _skills(project: Project, requirement_type: str) -> list[str]:
    return sorted(
        (
            link.skill.name
            for link in project.skill_links
            if link.requirement_type == requirement_type
        ),
        key=str.casefold,
    )


def _project_response(project: Project) -> ProjectResponse:
    return ProjectResponse(
        id=project.id,
        title=project.title,
        description=project.description,
        difficulty=project.difficulty,
        learning_outcomes=project.learning_outcomes,
        milestones=project.milestones,
        estimated_effort=project.estimated_effort,
        required_skills=_skills(project, "required"),
        optional_skills=_skills(project, "optional"),
    )


def recommend_projects(
    projects: Iterable[Project],
    extracted_skills: Iterable[str],
    min_required_matches: int | None = None,
) -> list[Recommendation]:
    skill_names = {skill.casefold() for skill in extracted_skills}
    minimum_matches = min_required_matches or settings.min_required_matches
    active_projects = [project for project in projects if project.is_active]
    recommendations: list[Recommendation] = []

    for difficulty in DIFFICULTIES:
        candidates: list[tuple[float, str, int, Project, list[str], list[str], list[str]]] = []
        for project in active_projects:
            if project.difficulty != difficulty:
                continue
            required = _skills(project, "required")
            optional = _skills(project, "optional")
            matched_required = [name for name in required if name.casefold() in skill_names]
            matched_optional = [name for name in optional if name.casefold() in skill_names]
            if len(matched_required) < minimum_matches:
                continue

            required_ratio = len(matched_required) / len(required) if required else 0
            optional_ratio = len(matched_optional) / len(optional) if optional else 0
            score = round(REQUIRED_WEIGHT * required_ratio + OPTIONAL_WEIGHT * optional_ratio, 4)
            missing_required = [name for name in required if name.casefold() not in skill_names]
            missing_optional = [name for name in optional if name.casefold() not in skill_names]
            candidates.append(
                (
                    score,
                    project.title.casefold(),
                    project.id,
                    project,
                    matched_required + matched_optional,
                    missing_required,
                    missing_optional,
                )
            )

        if not candidates:
            recommendations.append(
                Recommendation(
                    difficulty=difficulty,
                    reason=f"No {difficulty} project has enough required skills in common with this resume.",
                )
            )
            continue

        candidates.sort(key=lambda candidate: (-candidate[0], candidate[1], candidate[2]))
        score, _, _, project, matched, missing, missing_optional = candidates[0]
        matched_text = ", ".join(matched)
        reason = f"Your resume mentions {matched_text}, which matches this project's skills."
        if missing:
            reason += f" You may need to learn {', '.join(missing)} to complete its core requirements."
        recommendations.append(
            Recommendation(
                difficulty=difficulty,
                project=_project_response(project),
                matched_skills=matched,
                missing_skills=missing,
                missing_optional_skills=missing_optional,
                score=score,
                reason=reason,
            )
        )
    return recommendations
