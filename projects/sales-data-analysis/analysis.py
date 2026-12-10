"""Explore retail sales CSV data and export business summaries."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {"Order_ID", "Order_Date", "Product", "Region", "Quantity", "Unit_Price"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity", "Unit_Price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order_Date", "Quantity", "Unit_Price"]).copy()
    df = df[(df["Quantity"] > 0) & (df["Unit_Price"] >= 0)]
    df = df.drop_duplicates(subset=["Order_ID"])
    df["Revenue"] = df["Quantity"] * df["Unit_Price"]
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df


def analyze(df: pd.DataFrame, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    df.to_csv(output / "cleaned_sales.csv", index=False)

    product = df.groupby("Product", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
    region = df.groupby("Region", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
    monthly = df.groupby("Month", as_index=False)["Revenue"].sum().sort_values("Month")
    product.to_csv(output / "product_revenue.csv", index=False)
    region.to_csv(output / "region_revenue.csv", index=False)
    monthly.to_csv(output / "monthly_revenue.csv", index=False)

    for data, x, title, filename in [
        (product, "Product", "Revenue by Product", "product_revenue.png"),
        (region, "Region", "Revenue by Region", "region_revenue.png"),
        (monthly, "Month", "Monthly Revenue", "monthly_revenue.png"),
    ]:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        data.plot(kind="bar", x=x, y="Revenue", ax=ax, legend=False)
        ax.set_title(title)
        ax.set_ylabel("Revenue")
        ax.set_xlabel(x)
        plt.xticks(rotation=30, ha="right")
        fig.tight_layout()
        fig.savefig(output / filename, dpi=150)
        plt.close(fig)

    print(f"Orders analyzed: {len(df)}")
    print(f"Total revenue: {df['Revenue'].sum():,.2f}")
    print(f"Average order value: {df.groupby('Order_ID')['Revenue'].sum().mean():,.2f}")
    print(f"Reports saved in {output.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    if not args.input.exists():
        raise FileNotFoundError(args.input)
    data = load_data(args.input)
    if data.empty:
        raise ValueError("No valid sales rows found.")
    analyze(data, args.output)


if __name__ == "__main__":
    main()
