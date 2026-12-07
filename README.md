# Ecommerce Analyst Project

A beginner-friendly ecommerce analysis project using Python, pandas, SQLite, and matplotlib. The sample dataset is synthetic and is for practice only.

## Questions explored

- What are total revenue, orders, customers, and average order value?
- Which categories and products generate the most revenue?
- How does revenue change month by month?
- How many customers are repeat customers?

## Project layout

- `data/raw/orders.csv` — sample order-line dataset
- `data/processed/` — cleaned data and SQLite database
- `src/` — Python analysis scripts
- `dashboard.py` — interactive Streamlit dashboard
- `sql/analysis.sql` — product revenue query
- `reports/` — generated CSV reports and charts

## Run in VS Code (Windows PowerShell)

Open the project folder in VS Code, then choose **Terminal → New Terminal**.

Create the virtual environment and install the dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the analysis and generate reports:

```powershell
.\.venv\Scripts\python.exe src\analyze.py
.\.venv\Scripts\python.exe src\customer_analysis.py
.\.venv\Scripts\python.exe src\run_sql.py
.\.venv\Scripts\python.exe src\make_chart.py
streamlit run dashboard.py
```

The SQL runner loads the CSV into `data/processed/orders.db`, then runs `sql/analysis.sql`.

## Dataset meaning

Each row is one product line within an order. Line revenue is `quantity * unit_price`. An order with multiple products appears on multiple rows, so count distinct `order_id` values when counting orders.

## Findings

- Total revenue: **472.84** across **14 orders**.
- **Electronics** was the top category by revenue at **199.93**.
- **Desk Lamp** was the top product by revenue at **104.97**.
- Monthly revenue declined from **176.45** in January to **141.95** in March, about **19.6%**.
- **3 of 10 customers (30%)** were repeat customers.
- Customer **C001** had the highest customer revenue at **117.96** across 3 orders.

## Charts

### Monthly revenue

![Monthly Ecommerce Revenue](reports/monthly_revenue.png)

### Revenue by category

![Revenue by Product Category](reports/category_revenue.png)

## Recommendations to investigate

- Investigate why monthly revenue decreased from January to March.
- Test a campaign to encourage one-time customers to place another order.
- Review inventory and promotion plans for products with high revenue, such as Desk Lamp.
- Validate these ideas with a larger, real-world dataset before making business decisions.


