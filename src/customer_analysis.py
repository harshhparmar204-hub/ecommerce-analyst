from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "orders.csv"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "customer_analysis.csv"


def main() -> None:
    orders = pd.read_csv(INPUT_FILE, parse_dates=["order_date"])
    orders["revenue"] = orders["quantity"] * orders["unit_price"]

    customers = (
        orders.groupby("customer_id", as_index=False)
        .agg(
            order_count=("order_id", "nunique"),
            total_revenue=("revenue", "sum"),
            first_order=("order_date", "min"),
            last_order=("order_date", "max"),
        )
        .sort_values("total_revenue", ascending=False)
    )
    customers["total_revenue"] = customers["total_revenue"].round(2)
    customers["customer_type"] = customers["order_count"].apply(
        lambda count: "Repeat" if count > 1 else "One-time"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    customers.to_csv(OUTPUT_FILE, index=False)

    repeat_customers = int((customers["order_count"] > 1).sum())
    total_customers = int(customers["customer_id"].nunique())
    repeat_rate = repeat_customers / total_customers * 100
    print(f"Customers: {total_customers}")
    print(f"Repeat customers: {repeat_customers} ({repeat_rate:.1f}%)")
    print("\nTop customers by revenue:")
    print(customers[["customer_id", "order_count", "total_revenue", "customer_type"]].head(5).to_string(index=False))
    print(f"\nReport saved at: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()


