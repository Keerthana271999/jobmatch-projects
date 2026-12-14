from pydantic import BaseModel, Field

from app.schemas.project import Difficulty, ProjectResponse


class SkillEvidence(BaseModel):
    name: str
    evidence: str


class Recommendation(BaseModel):
    difficulty: Difficulty
    project: ProjectResponse | None = None
    matched_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)
    missing_optional_skills: list[str] = Field(default_factory=list)
    score: float | None = None
    reason: str


class RecommendationResponse(BaseModel):
    extracted_skills: list[str]
    skill_evidence: list[SkillEvidence]
    recommendations: list[Recommendation]
    message: str
