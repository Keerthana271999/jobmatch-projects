from __future__ import annotations

import re
from dataclasses import dataclass

from app.data.skill_dictionary import SKILLS, SkillDefinition


@dataclass(frozen=True)
class DetectedSkill:
    name: str
    evidence: str


def _alias_pattern(alias: str) -> re.Pattern[str]:
    escaped = re.escape(alias)
    return re.compile(rf"(?<!\w){escaped}(?!\w)", re.IGNORECASE)


def extract_skills(text: str, dictionary: tuple[SkillDefinition, ...] = SKILLS) -> list[DetectedSkill]:
    detected: list[DetectedSkill] = []
    for definition in dictionary:
        evidence = None
        for alias in sorted(definition.aliases, key=len, reverse=True):
            match = _alias_pattern(alias).search(text)
            if match:
                evidence = match.group(0)
                break
        if evidence is not None:
            detected.append(DetectedSkill(name=definition.name, evidence=evidence))
    return detected
