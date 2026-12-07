from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORTS_DIR = PROJECT_ROOT / "reports"
MONTHLY_FILE = REPORTS_DIR / "monthly_revenue.csv"
CATEGORY_FILE = REPORTS_DIR / "revenue_by_category.csv"


def save_bar_chart(data: pd.DataFrame, label_column: str, value_column: str,
                   title: str, x_label: str, output_file: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(data[label_column], data[value_column], color="#3B82F6")
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel("Revenue")
    ax.bar_label(bars, fmt="%.2f", padding=4)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(output_file, dpi=160)
    plt.close(fig)
    print(f"Chart saved at: {output_file}")


def main() -> None:
    if not MONTHLY_FILE.exists() or not CATEGORY_FILE.exists():
        raise FileNotFoundError("Run src/analyze.py first to create the CSV reports")

    monthly = pd.read_csv(MONTHLY_FILE)
    categories = pd.read_csv(CATEGORY_FILE).sort_values("revenue", ascending=False)
    save_bar_chart(monthly, "month", "revenue", "Monthly Ecommerce Revenue",
                   "Month", REPORTS_DIR / "monthly_revenue.png")
    save_bar_chart(categories, "category", "revenue", "Revenue by Product Category",
                   "Category", REPORTS_DIR / "category_revenue.png")


if __name__ == "__main__":
    main()
