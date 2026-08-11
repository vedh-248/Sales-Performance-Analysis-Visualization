"""
Sales Performance Analysis & Visualization

Run with built-in sample data:
    python sales_analysis.py

Run with a custom CSV:
    python sales_analysis.py --input data.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


REQUIRED_COLUMNS = {"Month", "Sales", "Profit", "Expenses"}


def sample_data() -> pd.DataFrame:
    """Return the built-in demonstration dataset."""
    return pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
        "Sales": [100, 120, 90, 140, 160],
        "Profit": [20, 25, 18, 30, 35],
        "Expenses": [80, 90, 70, 110, 125],
    })


def load_data(path: str | None) -> pd.DataFrame:
    """Load a CSV file or use the built-in sample."""
    if path is None:
        print("Using built-in sample dataset.")
        return sample_data()

    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Input file must have a .csv extension.")

    print(f"Loading: {file_path}")
    return pd.read_csv(file_path)


def validate_and_prepare(df: pd.DataFrame) -> pd.DataFrame:
    """Validate required fields and create derived metrics."""
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(sorted(missing))
        )

    result = df.copy()

    for column in ["Sales", "Profit", "Expenses"]:
        result[column] = pd.to_numeric(result[column], errors="coerce")

    if result.empty:
        raise ValueError("The dataset contains no rows.")

    if result[["Sales", "Profit", "Expenses"]].isna().any().any():
        raise ValueError(
            "Sales, Profit, and Expenses must contain numeric values."
        )

    result["Month"] = result["Month"].astype(str)

    # Derived KPIs
    result["Profit Margin (%)"] = (
        result["Profit"].div(result["Sales"].replace(0, pd.NA)) * 100
    )
    result["Expense Ratio (%)"] = (
        result["Expenses"].div(result["Sales"].replace(0, pd.NA)) * 100
    )

    return result


def save(fig: plt.Figure, output_dir: Path, filename: str) -> None:
    """Save a figure and close it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / filename, dpi=300, bbox_inches="tight")
    plt.close(fig)


def monthly_trends(df: pd.DataFrame, output_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))

    for metric in ["Sales", "Profit", "Expenses"]:
        ax.plot(
            df["Month"],
            df[metric],
            marker="o",
            linewidth=2,
            label=metric,
        )

    ax.set_title("Monthly Sales, Profit, and Expenses")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.legend()
    ax.grid(axis="y", alpha=0.25)

    save(fig, output_dir, "01_monthly_trends.png")


def sales_comparison(df: pd.DataFrame, output_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(df["Month"], df["Sales"], width=0.65)

    ax.set_title("Monthly Sales Performance")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    ax.grid(axis="y", alpha=0.25)

    save(fig, output_dir, "02_sales_by_month.png")


def sales_profit_relationship(df: pd.DataFrame, output_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        df["Sales"],
        df["Profit"],
        s=100,
        alpha=0.8,
    )

    for _, row in df.iterrows():
        ax.annotate(
            row["Month"],
            (row["Sales"], row["Profit"]),
            xytext=(6, 6),
            textcoords="offset points",
        )

    ax.set_title("Sales vs. Profit")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Profit")
    ax.grid(alpha=0.25)

    save(fig, output_dir, "03_sales_vs_profit.png")


def correlation_heatmap(df: pd.DataFrame, output_dir: Path) -> None:
    metrics = [
        "Sales",
        "Profit",
        "Expenses",
        "Profit Margin (%)",
        "Expense Ratio (%)",
    ]

    correlation = df[metrics].corr(numeric_only=True)

    fig, ax = plt.subplots(figsize=(9, 7))
    image = ax.imshow(correlation, aspect="auto")

    ax.set_xticks(range(len(metrics)), metrics, rotation=45, ha="right")
    ax.set_yticks(range(len(metrics)), metrics)
    ax.set_title("Business Metrics Correlation Matrix")

    for row in range(len(metrics)):
        for col in range(len(metrics)):
            ax.text(
                col,
                row,
                f"{correlation.iloc[row, col]:.2f}",
                ha="center",
                va="center",
            )

    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()

    save(fig, output_dir, "04_correlation_heatmap.png")


def sales_distribution(df: pd.DataFrame, output_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 7))

    ax.pie(
        df["Sales"],
        labels=df["Month"],
        autopct="%1.1f%%",
        startangle=90,
    )

    ax.set_title("Sales Distribution by Month")

    save(fig, output_dir, "05_sales_distribution.png")


def print_summary(df: pd.DataFrame) -> None:
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_expenses = df["Expenses"].sum()

    best_sales = df.loc[df["Sales"].idxmax()]
    best_profit = df.loc[df["Profit"].idxmax()]

    margin = total_profit / total_sales * 100 if total_sales else 0

    print("\n" + "=" * 56)
    print("SALES PERFORMANCE SUMMARY")
    print("=" * 56)
    print(f"Total Sales       : {total_sales:,.2f}")
    print(f"Total Profit      : {total_profit:,.2f}")
    print(f"Total Expenses    : {total_expenses:,.2f}")
    print(f"Overall Profit %  : {margin:.2f}%")
    print(
        f"Best Sales Month  : {best_sales['Month']} "
        f"({best_sales['Sales']:,.2f})"
    )
    print(
        f"Best Profit Month : {best_profit['Month']} "
        f"({best_profit['Profit']:,.2f})"
    )

    print("\nDescriptive Statistics:")
    print(
        df[["Sales", "Profit", "Expenses"]]
        .describe()
        .round(2)
        .to_string()
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze sales, profit, and expense data."
    )
    parser.add_argument(
        "--input",
        help="Path to a CSV containing Month, Sales, Profit, and Expenses.",
    )
    parser.add_argument(
        "--output",
        default="outputs",
        help="Directory for generated charts.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    try:
        df = validate_and_prepare(load_data(args.input))
        output_dir = Path(args.output)

        print_summary(df)

        monthly_trends(df, output_dir)
        sales_comparison(df, output_dir)
        sales_profit_relationship(df, output_dir)
        correlation_heatmap(df, output_dir)
        sales_distribution(df, output_dir)

        print(f"\nAnalysis complete.")
        print(f"Charts saved to: {output_dir.resolve()}")

    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
