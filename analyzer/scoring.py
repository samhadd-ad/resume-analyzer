from dataclasses import dataclass
from typing import Iterable, List, Set


@dataclass
class ScoringResult:
    score: int
    max_score: int
    percentage: float
    matched_keywords: List[str]
    missing_keywords: List[str]


def _normalize_keywords(keywords: Iterable[str]) -> Set[str]:
    return {k.lower().strip() for k in keywords if k.strip()}


def build_job_keywords(job_description: str) -> Set[str]:
    """Find the known IT skills mentioned in the job description.

    Uses the same skill vocabulary as the resume, so the comparison is
    skill-to-skill instead of against every word ("and", "the", ...).
    """
    from .skill_extractor import extract_skills_from_text

    return extract_skills_from_text(job_description).skills_found


def score_resume_against_job(resume_skills: Iterable[str], job_keywords: Iterable[str]) -> ScoringResult:
    resume_set = _normalize_keywords(resume_skills)
    job_set = _normalize_keywords(job_keywords)

    if not job_set:
        return ScoringResult(0, 0, 0.0, [], [])

    matched = sorted(job_set.intersection(resume_set))
    missing = sorted(job_set.difference(resume_set))

    score = len(matched)
    max_score = len(job_set)
    percentage = round((score / max_score) * 100, 2)

    return ScoringResult(
        score=score,
        max_score=max_score,
        percentage=percentage,
        matched_keywords=matched,
        missing_keywords=missing,
    )
