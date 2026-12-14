from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Project(Base):
    __tablename__ = "projects"
    __table_args__ = (
        CheckConstraint(
            "difficulty IN ('beginner', 'intermediate', 'advanced')",
            name="ck_project_difficulty",
        ),
        CheckConstraint("length(trim(title)) > 0", name="ck_project_title_not_empty"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(160), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    difficulty: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    learning_outcomes: Mapped[str] = mapped_column(Text, nullable=False, default="")
    milestones: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    estimated_effort: Mapped[Optional[str]] = mapped_column(String(80))
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now)

    skill_links: Mapped[list[ProjectSkill]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class Skill(Base):
    __tablename__ = "skills"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    category: Mapped[str] = mapped_column(String(40), nullable=False)

    project_links: Mapped[list[ProjectSkill]] = relationship(back_populates="skill")


class ProjectSkill(Base):
    __tablename__ = "project_skills"
    __table_args__ = (
        CheckConstraint(
            "requirement_type IN ('required', 'optional')",
            name="ck_project_skill_requirement_type",
        ),
    )

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="CASCADE"),
        primary_key=True,
    )
    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id", ondelete="CASCADE"),
        primary_key=True,
    )
    requirement_type: Mapped[str] = mapped_column(String(20), nullable=False)

    project: Mapped[Project] = relationship(back_populates="skill_links")
    skill: Mapped[Skill] = relationship(back_populates="project_links")
