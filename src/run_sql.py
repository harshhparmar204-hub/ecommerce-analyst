from pathlib import Path
import csv
import sqlite3

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = PROJECT_ROOT / "data" / "raw" / "orders.csv"
DB_FILE = PROJECT_ROOT / "data" / "processed" / "orders.db"
SQL_FILE = PROJECT_ROOT / "sql" / "analysis.sql"


def main() -> None:
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    with CSV_FILE.open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    with sqlite3.connect(DB_FILE) as connection:
        connection.execute("DROP TABLE IF EXISTS orders")
        connection.execute("""
            CREATE TABLE orders (
                order_id TEXT,
                order_date TEXT,
                customer_id TEXT,
                product TEXT,
                category TEXT,
                quantity INTEGER,
                unit_price REAL
            )
        """)
        connection.executemany(
            "INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?)",
            [(
                row["order_id"], row["order_date"], row["customer_id"],
                row["product"], row["category"], int(row["quantity"]),
                float(row["unit_price"]),
            ) for row in rows],
        )
        query = SQL_FILE.read_text(encoding="utf-8-sig")
        result = connection.execute(query)
        print(f"{result.description[0][0]} | {result.description[1][0]}")
        for category, revenue in result.fetchall():
            print(f"{category} | {revenue:.2f}")

    print(f"\nDatabase saved at: {DB_FILE}")


if __name__ == "__main__":
    main()

