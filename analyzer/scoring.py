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
    tokens = [t.lower().strip(".,:;()[]{}") for t in job_description.split()]
    return {t for t in tokens if len(t) > 2}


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
