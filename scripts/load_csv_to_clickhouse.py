
import os
from pathlib import Path

import pandas as pd
import clickhouse_connect
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

DATA_DIR = PROJECT_ROOT / "data"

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
    for table_name in table_names:
        csv_path = DATA_DIR / f"{table_name}.csv"

        if not csv_path.exists():
            print(f"SKIPPED: {table_name} - CSV file not found")
            continue

        dataframe = pd.read_csv(csv_path)

        # Clear existing rows to prevent duplicate loading.
        client.command(f"TRUNCATE TABLE `{table_name}`")

        client.insert_df(table_name, dataframe)

        print(f"Loaded {table_name}: {len(dataframe)} rows")

    print("\nCSV to ClickHouse loading completed.")

finally:
    client.close()
