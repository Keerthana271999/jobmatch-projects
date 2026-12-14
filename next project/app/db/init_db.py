from sqlalchemy.orm import Session

from app.data.seed_projects import seed_projects
from app.db import session
from app.db.base import Base
from app.db.models import Project, ProjectSkill, RecommendationItem, RecommendationRun, Skill


def initialize_database() -> None:
    Base.metadata.create_all(bind=session.engine)
    db: Session = session.SessionLocal()
    try:
        seed_projects(db)
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
