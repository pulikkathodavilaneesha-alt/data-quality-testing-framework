
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_quality.data_loader import load_all_tables

# Load corrupted datasets
data_dir = PROJECT_ROOT / "data" / "corrupted"

tables = load_all_tables(data_dir)

print("Data loading successful!")
print("Number of tables:", len(tables))

for table_name, dataframe in tables.items():
    print(
        f"Table: {table_name} | "
        f"Rows: {len(dataframe)} | "
        f"Columns: {len(dataframe.columns)}"
    )

print("\nCSV data loader working successfully!")
