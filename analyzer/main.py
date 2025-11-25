import argparse
from pathlib import Path

from .text_extraction import extract_text_from_pdf
from .skill_extractor import extract_skills_from_text
from .scoring import build_job_keywords, score_resume_against_job


def load_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def main() -> None:
    parser = argparse.ArgumentParser(description="Resume Analyzer - AI Project")
    parser.add_argument("--resume", type=str, required=True, help="Path to the resume PDF file")
    parser.add_argument("--job", type=str, required=True, help="Path to a text file containing the job description")
    args = parser.parse_args()

    resume_path = Path(args.resume)
    job_path = Path(args.job)

    if not resume_path.exists():
        raise SystemExit(f"Resume PDF not found: {resume_path}")
    if not job_path.exists():
        raise SystemExit(f"Job description file not found: {job_path}")

    print("=== RESUME ANALYZER ===\n")
    print(f"Resume: {resume_path}")
    print(f"Job description: {job_path}\n")

    print("[1/3] Extracting text from resume PDF ...")
    resume_text = extract_text_from_pdf(str(resume_path))

    print("[2/3] Extracting skills from resume ...")
    analysis = extract_skills_from_text(resume_text)
    skills = sorted(analysis.skills_found)

    print(f"  Found {len(skills)} skill(s):")
    for s in skills:
        print(f"   - {s}")
    print()

    print("[3/3] Scoring against job description ...")
    job_text = load_text_file(job_path)
    job_keywords = build_job_keywords(job_text)
    result = score_resume_against_job(skills, job_keywords)

    print("\n=== RESULTS ===")
    print(f"Match score: {result.score} / {result.max_score} ({result.percentage}%)\n")

    print("Matched keywords (present in both resume skills & job description):")
    if result.matched_keywords:
        for k in result.matched_keywords:
            print(f"  - {k}")
    else:
        print("  (none)")

    print("\nMissing / suggested keywords (appear in job but not resume skills):")
    if result.missing_keywords:
        for k in result.missing_keywords:
            print(f"  - {k}")
    else:
        print("  (none)")


if __name__ == "__main__":
    main()
