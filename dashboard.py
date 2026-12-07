from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent
REPORTS_DIR = PROJECT_ROOT / "reports"

st.set_page_config(page_title="Ecommerce Analyst Dashboard", layout="wide")
st.title("Ecommerce Analyst Dashboard")
st.caption("Practice dataset • Revenue is calculated as quantity × unit price")

kpis = pd.read_csv(REPORTS_DIR / "kpis.csv").set_index("metric")["value"]
monthly = pd.read_csv(REPORTS_DIR / "monthly_revenue.csv")
categories = pd.read_csv(REPORTS_DIR / "revenue_by_category.csv")
customers = pd.read_csv(REPORTS_DIR / "customer_analysis.csv")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total revenue", f"${kpis['total_revenue']:,.2f}")
col2.metric("Orders", f"{int(kpis['total_orders'])}")
col3.metric("Customers", f"{int(kpis['unique_customers'])}")
col4.metric("Average order value", f"${kpis['average_order_value']:,.2f}")

st.subheader("Revenue by month")
st.bar_chart(monthly.set_index("month")["revenue"])

st.subheader("Revenue by category")
st.bar_chart(categories.set_index("category")["revenue"])

st.subheader("Top customers by revenue")
st.dataframe(
    customers[["customer_id", "order_count", "total_revenue", "customer_type"]]
    .sort_values("total_revenue", ascending=False)
    .head(10),
    width="stretch",
    hide_index=True,
)

st.info("This dashboard uses a small synthetic practice dataset. Treat the findings as examples, not real business results.")

