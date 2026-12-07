from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "orders.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
REQUIRED_COLUMNS = {
    "order_id", "order_date", "customer_id", "product",
    "category", "quantity", "unit_price",
}


def main() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    orders = pd.read_csv(INPUT_FILE)
    missing = REQUIRED_COLUMNS - set(orders.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")

    orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
    orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
    orders["unit_price"] = pd.to_numeric(orders["unit_price"], errors="coerce")
    orders = orders.dropna(subset=["order_id", "order_date", "customer_id", "quantity", "unit_price"])
    orders = orders[(orders["quantity"] > 0) & (orders["unit_price"] >= 0)].copy()

    if orders.empty:
        raise ValueError("No valid rows remain after cleaning the dataset.")

    orders["revenue"] = orders["quantity"] * orders["unit_price"]
    orders["month"] = orders["order_date"].dt.to_period("M").astype(str)

    order_totals = orders.groupby("order_id")["revenue"].sum()
    kpis = pd.DataFrame([
        {"metric": "total_revenue", "value": round(orders["revenue"].sum(), 2)},
        {"metric": "total_orders", "value": int(orders["order_id"].nunique())},
        {"metric": "unique_customers", "value": int(orders["customer_id"].nunique())},
        {"metric": "average_order_value", "value": round(order_totals.mean(), 2)},
        {"metric": "units_sold", "value": int(orders["quantity"].sum())},
    ])
    category_report = (
        orders.groupby("category", as_index=False)
        .agg(revenue=("revenue", "sum"), units_sold=("quantity", "sum"))
        .sort_values("revenue", ascending=False)
    )
    monthly_report = (
        orders.groupby("month", as_index=False)
        .agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"))
        .sort_values("month")
    )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    orders.to_csv(PROCESSED_DIR / "clean_orders.csv", index=False)
    kpis.to_csv(REPORTS_DIR / "kpis.csv", index=False)
    category_report.to_csv(REPORTS_DIR / "revenue_by_category.csv", index=False)
    monthly_report.to_csv(REPORTS_DIR / "monthly_revenue.csv", index=False)

    print("Ecommerce analysis complete.\n")
    print(kpis.to_string(index=False))
    print(f"\nReports saved in: {REPORTS_DIR}")


if __name__ == "__main__":
    main()
