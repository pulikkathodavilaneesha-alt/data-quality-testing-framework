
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

try:
    tables = client.query("SHOW TABLES").result_rows

    print("CLICKHOUSE TABLE SCHEMA VERIFICATION")
    print("=" * 45)

    for row in tables:
        table_name = row[0]

        columns = client.query(
            f"DESCRIBE TABLE `{table_name}`"
        ).result_rows

        print(f"\nTable: {table_name}")

        for column in columns:
            print(f"  {column[0]} : {column[1]}")

    print(f"\nTotal tables found: {len(tables)}")

finally:
    client.close()
