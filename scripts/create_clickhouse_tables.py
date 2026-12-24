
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

tables = {
    "organisations": """
        CREATE TABLE IF NOT EXISTS organisations (
            organisation_id UInt32,
            organisation_name String
        ) ENGINE = MergeTree()
        ORDER BY organisation_id
    """,

    "advisors": """
        CREATE TABLE IF NOT EXISTS advisors (
            advisor_id UInt32,
            organisation_id UInt32,
            advisor_name String
        ) ENGINE = MergeTree()
        ORDER BY advisor_id
    """,

    "clients": """
        CREATE TABLE IF NOT EXISTS clients (
            client_id UInt32,
            organisation_id UInt32,
            advisor_id UInt32,
            client_name String
        ) ENGINE = MergeTree()
        ORDER BY client_id
    """,

    "accounts": """
        CREATE TABLE IF NOT EXISTS accounts (
            account_id UInt32,
            organisation_id UInt32,
            client_id UInt32
        ) ENGINE = MergeTree()
        ORDER BY account_id
    """,

    "fee_schedules": """
        CREATE TABLE IF NOT EXISTS fee_schedules (
            fee_id UInt32,
            organisation_id UInt32,
            account_id UInt32,
            fee_percentage Float64
        ) ENGINE = MergeTree()
        ORDER BY fee_id
    """,

    "holdings": """
        CREATE TABLE IF NOT EXISTS holdings (
            holding_id UInt32,
            organisation_id UInt32,
            portfolio_id UInt32,
            security_id UInt32,
            quantity UInt32
        ) ENGINE = MergeTree()
        ORDER BY holding_id
    """,

    "portfolios": """
        CREATE TABLE IF NOT EXISTS portfolios (
            portfolio_id UInt32,
            organisation_id UInt32,
            account_id UInt32
        ) ENGINE = MergeTree()
        ORDER BY portfolio_id
    """,

    "securities": """
        CREATE TABLE IF NOT EXISTS securities (
            security_id UInt32,
            security_name String,
            security_type String
        ) ENGINE = MergeTree()
        ORDER BY security_id
    """,

    "trades": """
        CREATE TABLE IF NOT EXISTS trades (
            trade_id UInt32,
            organisation_id UInt32,
            portfolio_id UInt32,
            security_id UInt32,
            quantity UInt32
        ) ENGINE = MergeTree()
        ORDER BY trade_id
    """,

    "transactions": """
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id UInt32,
            organisation_id UInt32,
            account_id UInt32,
            amount Float64
        ) ENGINE = MergeTree()
        ORDER BY transaction_id
    """
}

try:
    for table_name, query in tables.items():
        client.command(query)
        print(f"Created or verified table: {table_name}")

    print(f"\nTotal tables created or verified: {len(tables)}")

finally:
    client.close()
