
import os
import sys
from pathlib import Path

import clickhouse_connect
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def test_clickhouse_connection():
    host = os.getenv("CLICKHOUSE_HOST")
    port = int(os.getenv("CLICKHOUSE_PORT", "8443"))
    user = os.getenv("CLICKHOUSE_USER", "default")
    password = os.getenv("CLICKHOUSE_PASSWORD")
    database = os.getenv("CLICKHOUSE_DATABASE", "default")

    if not host or not password:
        print("ERROR: ClickHouse host or password is missing in .env")
        return 1

    client = None

    try:
        client = clickhouse_connect.get_client(
            host=host,
            port=port,
            username=user,
            password=password,
            database=database,
            secure=True
        )

        result = client.query("SELECT 1").result_set

        if result[0][0] == 1:
            print("ClickHouse connection: SUCCESS")
            print("Test query SELECT 1: PASSED")
            return 0

        print("ClickHouse connection: FAILED")
        return 1

    except Exception as error:
        print("ClickHouse connection: FAILED")
        print(f"Error type: {type(error).__name__}")
        print("Check your host, credentials, network and service status.")
        return 1

    finally:
        if client is not None:
            client.close()


if __name__ == "__main__":
    sys.exit(test_clickhouse_connection())
