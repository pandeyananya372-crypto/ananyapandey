"""Compare resume and job-description text using transparent keyword matching."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

DEFAULT_KEYWORDS = {
    "python", "sql", "excel", "power bi", "tableau", "pandas",
    "communication", "data analysis", "machine learning", "java",
    "html", "css", "git", "statistics", "data visualization",
}


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def compare(resume: str, job: str, keywords: set[str]) -> tuple[list[str], list[str]]:
    resume_text, job_text = normalize(resume), normalize(job)
    relevant = sorted(word for word in keywords if word in job_text)
    matched = [word for word in relevant if word in resume_text]
    missing = [word for word in relevant if word not in resume_text]
    return matched, missing


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume", type=Path, required=True)
    parser.add_argument("--job", type=Path, required=True)
    args = parser.parse_args()
    if not args.resume.is_file() or not args.job.is_file():
        raise FileNotFoundError("Please provide existing resume and job-description text files.")

    matched, missing = compare(
        args.resume.read_text(encoding="utf-8"),
        args.job.read_text(encoding="utf-8"),
        DEFAULT_KEYWORDS,
    )
    total = len(matched) + len(missing)
    coverage = (len(matched) / total * 100) if total else 0
    print(f"Keyword coverage: {coverage:.1f}% ({len(matched)}/{total})")
    print("\nMatched keywords:")
    print("\n".join(f"- {item}" for item in matched) or "- None")
    print("\nKeywords to review:")
    print("\n".join(f"- {item}" for item in missing) or "- None")
    print("\nNote: This is a basic keyword check, not an assessment of candidate suitability.")


if __name__ == "__main__":
    main()
