
import pandas as pd
from pathlib import Path


def load_csv_table(table_name, data_dir):
    """Load one CSV table into a Pandas DataFrame."""

    file_path = Path(data_dir) / f"{table_name}.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    return pd.read_csv(file_path)


def load_all_tables(data_dir):
    """Load all CSV datasets from a directory."""

    data_dir = Path(data_dir)

    if not data_dir.exists():
        raise FileNotFoundError(
            f"Data directory not found: {data_dir}"
        )

    tables = {}

    for file_path in data_dir.glob("*.csv"):
        table_name = file_path.stem
        tables[table_name] = pd.read_csv(file_path)

    if not tables:
        raise ValueError("No CSV datasets found.")

    return tables
