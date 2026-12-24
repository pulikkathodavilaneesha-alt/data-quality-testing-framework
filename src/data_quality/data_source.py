
from abc import ABC, abstractmethod

import clickhouse_connect

from data_quality.data_loader import load_all_tables


class DataSource(ABC):
    """Common interface for different data sources."""

    @abstractmethod
    def load_tables(self):
        """Load all available tables."""
        pass


class CsvDataSource(DataSource):
    """Data source implementation for CSV files."""

    def __init__(self, data_dir):
        self.data_dir = data_dir

    def load_tables(self):
        return load_all_tables(self.data_dir)



class ClickHouseDataSource(DataSource):
    """Data source implementation for ClickHouse."""

    def __init__(
        self,
        host,
        port,
        username,
        password,
        database="default"
    ):
        self.client = clickhouse_connect.get_client(
            host=host,
            port=port,
            username=username,
            password=password,
            database=database,
            secure=True
        )

    def load_tables(self):
        """Load ClickHouse tables into pandas DataFrames."""

        import pandas as pd

        table_rows = self.client.query(
            "SHOW TABLES"
        ).result_rows

        tables = {}

        for row in table_rows:
            table_name = row[0]

            result = self.client.query(
                f"SELECT * FROM `{table_name}`"
            )

            dataframe = pd.DataFrame(
                result.result_rows,
                columns=result.column_names
            )

            tables[table_name] = dataframe

            print(
                f"Loaded ClickHouse table: "
                f"{table_name} ({len(dataframe)} rows)"
            )

        return tables

    def close(self):
        """Close the ClickHouse connection."""
        self.client.close()
