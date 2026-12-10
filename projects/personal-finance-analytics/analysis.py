"""Clean and analyze a personal-finance transactions CSV."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def load_transactions(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [str(column).strip() for column in df.columns]

    amount_column = "Amount_INR" if "Amount_INR" in df.columns else "Amount"
    required = {"Date", amount_column}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(sorted(missing))}")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", dayfirst=True)
    df[amount_column] = pd.to_numeric(
        df[amount_column].astype(str).str.replace(",", "", regex=False).str.replace("₹", "", regex=False),
        errors="coerce",
    )
    df = df.dropna(subset=["Date", amount_column]).copy()
    df = df.rename(columns={amount_column: "Amount_INR"})

    for column in ["Category", "Type", "Payment_Method", "Description", "City"]:
        if column not in df.columns:
            df[column] = "Unknown"
        df[column] = df[column].fillna("Unknown").astype(str).str.strip().replace("", "Unknown")

    if "Transaction_ID" in df.columns:
        df = df.drop_duplicates(subset=["Transaction_ID"])
    else:
        df = df.drop_duplicates()

    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df.sort_values("Date")


def create_outputs(df: pd.DataFrame, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_dir / "cleaned_transactions.csv", index=False)

    category_summary = (
        df.groupby("Category", as_index=False)["Amount_INR"]
        .sum()
        .sort_values("Amount_INR", ascending=False)
    )
    monthly_summary = (
        df.groupby("Month", as_index=False)["Amount_INR"]
        .sum()
        .sort_values("Month")
    )
    category_summary.to_csv(output_dir / "category_summary.csv", index=False)
    monthly_summary.to_csv(output_dir / "monthly_summary.csv", index=False)

    fig, ax = plt.subplots(figsize=(9, 5))
    category_summary.plot(
        kind="bar", x="Category", y="Amount_INR", ax=ax, legend=False
    )
    ax.set_title("Transaction Amount by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount (INR)")
    plt.xticks(rotation=35, ha="right")
    fig.tight_layout()
    fig.savefig(output_dir / "category_summary.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    monthly_summary.plot(
        kind="line", x="Month", y="Amount_INR", marker="o", ax=ax, legend=False
    )
    ax.set_title("Monthly Transaction Amount")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (INR)")
    plt.xticks(rotation=35, ha="right")
    fig.tight_layout()
    fig.savefig(output_dir / "monthly_summary.png", dpi=150)
    plt.close(fig)

    print(f"Transactions analyzed: {len(df)}")
    print(f"Total transaction amount: ₹{df['Amount_INR'].sum():,.2f}")
    print(f"Outputs saved to: {output_dir.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Path to transactions CSV")
    parser.add_argument(
        "--output", type=Path, default=Path("outputs"), help="Output directory"
    )
    args = parser.parse_args()

    if not args.input.exists():
        raise FileNotFoundError(f"Input file not found: {args.input}")

    transactions = load_transactions(args.input)
    if transactions.empty:
        raise ValueError("No valid transactions found after cleaning.")
    create_outputs(transactions, args.output)


if __name__ == "__main__":
    main()
