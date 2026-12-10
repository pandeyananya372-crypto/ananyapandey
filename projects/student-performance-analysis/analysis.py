"""Analyze fictional student scores and attendance."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

SUBJECTS = ["Math", "English", "Science"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    args = parser.parse_args()

    if not args.input.is_file():
        raise FileNotFoundError(args.input)

    df = pd.read_csv(args.input)
    required = {"Student_ID", "Attendance_Percent", *SUBJECTS}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")

    for col in [*SUBJECTS, "Attendance_Percent"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=[*SUBJECTS, "Attendance_Percent"]).drop_duplicates("Student_ID")
    if df.empty:
        raise ValueError("No valid student rows found.")

    args.output.mkdir(parents=True, exist_ok=True)
    df["Average_Score"] = df[SUBJECTS].mean(axis=1).round(2)
    df["Attendance_Band"] = pd.cut(
        df["Attendance_Percent"], bins=[0, 75, 90, 100],
        labels=["Below 76%", "76–90%", "Above 90%"], include_lowest=True
    )
    df.to_csv(args.output / "cleaned_student_data.csv", index=False)

    subject_summary = df[SUBJECTS].mean().rename_axis("Subject").reset_index(name="Average_Score")
    attendance_summary = df.groupby("Attendance_Band", observed=False)["Average_Score"].mean().reset_index()
    subject_summary.to_csv(args.output / "subject_summary.csv", index=False)
    attendance_summary.to_csv(args.output / "attendance_summary.csv", index=False)

    fig, ax = plt.subplots(figsize=(7, 4))
    subject_summary.plot(kind="bar", x="Subject", y="Average_Score", ax=ax, legend=False)
    ax.set_title("Average Score by Subject")
    ax.set_ylabel("Average marks")
    ax.set_xlabel("Subject")
    fig.tight_layout()
    fig.savefig(args.output / "subject_averages.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(df["Attendance_Percent"], df["Average_Score"])
    ax.set_title("Attendance vs Average Score")
    ax.set_xlabel("Attendance (%)")
    ax.set_ylabel("Average marks")
    fig.tight_layout()
    fig.savefig(args.output / "attendance_vs_score.png", dpi=150)
    plt.close(fig)

    print(f"Students analyzed: {len(df)}")
    print(f"Overall average score: {df['Average_Score'].mean():.2f}")
    print(f"Outputs saved to: {args.output.resolve()}")
    print("Note: This is descriptive analysis; correlation does not prove causation.")


if __name__ == "__main__":
    main()
