
from pathlib import Path
import pandas as pd

data_dir = Path("data")

for file in data_dir.glob("*.csv"):
    df = pd.read_csv(file)

    print(f"\nTable: {file.stem}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
