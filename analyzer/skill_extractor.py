import re
from dataclasses import dataclass
from typing import List, Set

import spacy

IT_SKILLS = [
    "python",
    "java",
    "c++",
    "c",
    "javascript",
    "typescript",
    "sql",
    "bash",
    "php",
    "c#",
    "go",
    "react",
    "node.js",
    "nodejs",
    "express",
    "django",
    "flask",
    ".net",
    "spring",
    "mysql",
    "postgresql",
    "mongodb",
    "redis",
    "git",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "linux",
    "windows server",
    "rest api",
    "microservices",
    "oop",
    "data structures",
    "algorithms",
    "networking",
    "tcp/ip",
    "ci/cd",
    "unit testing",
    "integration testing",
    "help desk",
    "technical support",
    "it support",
    "system administration",
]


@dataclass
class ResumeAnalysis:
    plain_text: str
    normalized_tokens: List[str]
    skills_found: Set[str]


def _normalize_skill(skill: str) -> str:
    return skill.lower().strip()


def extract_skills_from_text(text: str) -> ResumeAnalysis:
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    tokens = [t.text.lower() for t in doc if not t.is_punct and not t.is_space]

    found: Set[str] = set()
    normalized_vocab = [_normalize_skill(s) for s in IT_SKILLS]

    token_set = set(tokens)
    for skill in normalized_vocab:
        if skill in token_set:
            found.add(skill)

    # Multi-word skills ("rest api") and skills with symbols ("ci/cd", "node.js", "c#")
    # are split by the tokenizer, so search for them in the full text instead.
    lowered_text = text.lower()
    for skill in normalized_vocab:
        if skill.isalnum():
            continue
        if re.search(r"(?<![\w])" + re.escape(skill) + r"(?![\w])", lowered_text):
            found.add(skill)

    return ResumeAnalysis(plain_text=text, normalized_tokens=tokens, skills_found=found)
