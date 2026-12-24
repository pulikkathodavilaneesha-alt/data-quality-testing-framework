
import os
from pathlib import Path

import clickhouse_connect
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

client = clickhouse_connect.get_client(
    host=os.getenv("CLICKHOUSE_HOST"),
    port=int(os.getenv("CLICKHOUSE_PORT", "8443")),
    username=os.getenv("CLICKHOUSE_USER", "default"),
    password=os.getenv("CLICKHOUSE_PASSWORD"),
    database=os.getenv("CLICKHOUSE_DATABASE", "default"),
    secure=True
)

table_names = [
    "organisations",
    "advisors",
    "clients",
    "accounts",
    "fee_schedules",
    "holdings",
    "portfolios",
    "securities",
    "trades",
    "transactions"
]

try:
    total_rows = 0

    print("CLICKHOUSE DATA VERIFICATION")
    print("=" * 45)

    for table_name in table_names:
        result = client.query(
            f"SELECT count() FROM `{table_name}`"
        )

        row_count = result.result_rows[0][0]
        total_rows += row_count

        print(f"{table_name}: {row_count} rows")

    print("=" * 45)
    print(f"TOTAL TABLES: {len(table_names)}")
    print(f"TOTAL ROWS: {total_rows}")

    if total_rows == 37:
        print("\nDATA VERIFICATION: PASSED")
    else:
        print("\nDATA VERIFICATION: CHECK REQUIRED")

finally:
    client.close()
