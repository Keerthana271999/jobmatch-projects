from dataclasses import dataclass


@dataclass(frozen=True)
class SkillDefinition:
    name: str
    category: str
    aliases: tuple[str, ...]


SKILLS: tuple[SkillDefinition, ...] = (
    SkillDefinition("Python", "language", ("python",)),
    SkillDefinition("Java", "language", ("java",)),
    SkillDefinition("JavaScript", "language", ("javascript", "js")),
    SkillDefinition("C++", "language", ("c++", "cpp")),
    SkillDefinition("SQL", "database", ("sql",)),
    SkillDefinition("MySQL", "database", ("mysql",)),
    SkillDefinition("PostgreSQL", "database", ("postgresql", "postgres")),
    SkillDefinition("SQLite", "database", ("sqlite",)),
    SkillDefinition("FastAPI", "framework", ("fastapi", "fast api")),
    SkillDefinition("Flask", "framework", ("flask",)),
    SkillDefinition("Django", "framework", ("django",)),
    SkillDefinition("SQLAlchemy", "framework", ("sqlalchemy", "sql alchemy")),
    SkillDefinition("HTML", "frontend", ("html",)),
    SkillDefinition("CSS", "frontend", ("css",)),
    SkillDefinition("Git", "tool", ("git",)),
    SkillDefinition("GitHub", "tool", ("github", "git hub")),
    SkillDefinition("REST API", "concept", ("rest api", "restful api", "restful apis")),
    SkillDefinition("Data Structures", "concept", ("data structures", "data structure")),
    SkillDefinition("System Design", "concept", ("system design",)),
)
