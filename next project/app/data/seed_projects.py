from sqlalchemy import select
from sqlalchemy.orm import Session

from app.data.skill_dictionary import SKILLS
from app.db.models.project import Project, ProjectSkill, Skill


PROJECTS = (
    {
        "title": "Personal Expense Tracker",
        "description": "Build an app to record expenses, organize transactions, and review spending.",
        "difficulty": "beginner",
        "required": ("Python", "SQL"),
        "optional": ("Git",),
        "outcomes": "Practise data modeling, input validation, and basic reporting.",
        "milestones": ["Create expense records", "Store data in a relational database", "Summarize spending by category"],
        "effort": "1-2 weeks",
    },
    {
        "title": "To-Do List Web App",
        "description": "Create a simple web app for creating, completing, and organizing tasks.",
        "difficulty": "beginner",
        "required": ("Python", "HTML", "CSS"),
        "optional": ("SQL", "Git"),
        "outcomes": "Practise a small web application, accessible forms, and CRUD workflows.",
        "milestones": ["Add and complete tasks", "Persist tasks", "Add responsive styling"],
        "effort": "1-2 weeks",
    },
    {
        "title": "GitHub Repository Activity Dashboard",
        "description": "Build a dashboard that summarizes activity for selected GitHub repositories.",
        "difficulty": "beginner",
        "required": ("Python", "Git", "GitHub"),
        "optional": ("HTML", "CSS"),
        "outcomes": "Practise working with repository data, parsing, and clear summaries.",
        "milestones": ["Choose a repository", "Collect public activity data", "Display a weekly summary"],
        "effort": "1-2 weeks",
    },
    {
        "title": "Personal Reading Log",
        "description": "Track books, reading progress, and personal ratings in a small application.",
        "difficulty": "beginner",
        "required": ("Python", "SQLite"),
        "optional": ("HTML", "CSS", "Git"),
        "outcomes": "Practise structured data, validation, and simple search.",
        "milestones": ["Add books and progress", "Filter by reading status", "Show reading statistics"],
        "effort": "1 week",
    },
    {
        "title": "Book Review API",
        "description": "Create a REST API for books and reviews with persistent relational storage.",
        "difficulty": "intermediate",
        "required": ("Python", "FastAPI", "SQLAlchemy"),
        "optional": ("SQL", "REST API", "Git"),
        "outcomes": "Practise API design, ORM relationships, validation, and automated tests.",
        "milestones": ["Model books and reviews", "Add CRUD endpoints", "Document and test the API"],
        "effort": "2-3 weeks",
    },
    {
        "title": "Job Application Tracker",
        "description": "Build a web application to organize job applications, notes, and follow-up dates.",
        "difficulty": "intermediate",
        "required": ("Python", "FastAPI", "SQL"),
        "optional": ("HTML", "CSS", "SQLAlchemy"),
        "outcomes": "Practise API and database integration with a useful browser interface.",
        "milestones": ["Create application records", "Add status and follow-up filters", "Build a responsive dashboard"],
        "effort": "2-3 weeks",
    },
    {
        "title": "Resume Project Recommendation API",
        "description": "Analyze explicitly listed resume skills and recommend projects using explainable rules.",
        "difficulty": "intermediate",
        "required": ("Python", "FastAPI", "SQL"),
        "optional": ("SQLAlchemy", "REST API", "Git"),
        "outcomes": "Practise file validation, deterministic matching, and API response design.",
        "milestones": ["Extract text from a document", "Match a curated skill dictionary", "Explain project matches"],
        "effort": "2-4 weeks",
    },
    {
        "title": "Learning Resource Catalog",
        "description": "Create a searchable catalog that links learning topics to curated resources.",
        "difficulty": "intermediate",
        "required": ("Python", "SQLAlchemy", "REST API"),
        "optional": ("FastAPI", "HTML", "CSS"),
        "outcomes": "Practise relational modeling, search filters, and API boundaries.",
        "milestones": ["Model topics and resources", "Add search and category filters", "Write API tests"],
        "effort": "2-3 weeks",
    },
    {
        "title": "Project Discovery Platform",
        "description": "Build a modular platform that matches project opportunities to a transparent skills catalog.",
        "difficulty": "advanced",
        "required": ("Python", "FastAPI", "SQL", "System Design"),
        "optional": ("SQLAlchemy", "GitHub", "REST API"),
        "outcomes": "Practise modular services, explainable ranking, and resilient database-backed APIs.",
        "milestones": ["Define project and skill domains", "Implement ranking and audit history", "Add operational health checks"],
        "effort": "4-6 weeks",
    },
    {
        "title": "Multi-user Learning Management Platform",
        "description": "Design a platform for courses, progress tracking, and collaborative learning workflows.",
        "difficulty": "advanced",
        "required": ("Python", "FastAPI", "SQLAlchemy", "System Design"),
        "optional": ("Git", "GitHub", "REST API"),
        "outcomes": "Practise service boundaries, relational data design, and maintainable API contracts.",
        "milestones": ["Model courses and progress", "Design role-aware workflows", "Add reporting and integration tests"],
        "effort": "5-8 weeks",
    },
    {
        "title": "Scalable Recommendation Service",
        "description": "Create an explainable recommendation service with a database-backed catalog and usage history.",
        "difficulty": "advanced",
        "required": ("Python", "SQL", "System Design", "REST API"),
        "optional": ("FastAPI", "SQLAlchemy", "GitHub"),
        "outcomes": "Practise deterministic ranking, persistence, observability, and scaling trade-offs.",
        "milestones": ["Define ranking signals", "Persist recommendation snapshots", "Measure and document performance"],
        "effort": "4-6 weeks",
    },
    {
        "title": "Developer Portfolio Analytics",
        "description": "Combine project metadata and repository activity into an evidence-based portfolio overview.",
        "difficulty": "advanced",
        "required": ("Python", "GitHub", "SQL", "System Design"),
        "optional": ("FastAPI", "JavaScript", "REST API"),
        "outcomes": "Practise data integration, domain modeling, and presentation of traceable insights.",
        "milestones": ["Ingest repository metadata", "Define portfolio metrics", "Build a versioned analytics API"],
        "effort": "4-6 weeks",
    },
)


def seed_projects(db: Session) -> None:
    categories = {definition.name: definition.category for definition in SKILLS}
    skills: dict[str, Skill] = {}
    for name, category in categories.items():
        skill = db.scalar(select(Skill).where(Skill.name == name))
        if skill is None:
            skill = Skill(name=name, category=category)
            db.add(skill)
            db.flush()
        skills[name] = skill

    for data in PROJECTS:
        project = db.scalar(select(Project).where(Project.title == data["title"]))
        if project is None:
            project = Project(title=data["title"])
            db.add(project)
        project.description = data["description"]
        project.difficulty = data["difficulty"]
        project.learning_outcomes = data["outcomes"]
        project.milestones = list(data["milestones"])
        project.estimated_effort = data["effort"]
        project.is_active = True
        project.skill_links.clear()
        project.skill_links.extend(
            ProjectSkill(skill=skills[name], requirement_type="required")
            for name in data["required"]
        )
        project.skill_links.extend(
            ProjectSkill(skill=skills[name], requirement_type="optional")
            for name in data["optional"]
        )
