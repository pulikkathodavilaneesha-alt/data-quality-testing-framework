
import pandas as pd
from pathlib import Path

# Project folders
DATA_DIR = Path("data")
CORRUPTED_DIR = DATA_DIR / "corrupted"

CORRUPTED_DIR.mkdir(parents=True, exist_ok=True)

# Load all original CSV files
tables = {}

for file_path in DATA_DIR.glob("*.csv"):
    tables[file_path.stem] = pd.read_csv(file_path)

# ERROR 1: Duplicate primary key in clients
clients = tables["clients"]
duplicate_row = clients.iloc[[0]].copy()

tables["clients"] = pd.concat(
    [clients, duplicate_row],
    ignore_index=True
)

# ERROR 2: Missing required organisation_id in accounts
accounts = tables["accounts"]
accounts.loc[0, "organisation_id"] = pd.NA

# ERROR 3: Cross-tenant data mismatch in holdings
holdings = tables["holdings"]
portfolios = tables["portfolios"]
organisations = tables["organisations"]

# Find the organisation associated with the first holding's portfolio
first_portfolio_id = holdings.loc[0, "portfolio_id"]

portfolio_org = portfolios.loc[
    portfolios["portfolio_id"] == first_portfolio_id,
    "organisation_id"
].iloc[0]

# Select a different valid organisation
other_orgs = organisations[
    organisations["organisation_id"] != portfolio_org
]

different_org = other_orgs.iloc[0]["organisation_id"]

# Change the holding's organisation to another organisation
holdings.loc[0, "organisation_id"] = different_org

# Save all datasets into the corrupted folder
for table_name, dataframe in tables.items():
    output_path = CORRUPTED_DIR / f"{table_name}.csv"
    dataframe.to_csv(output_path, index=False)

print("Three intentional data-quality errors introduced.")
print(f"Corrupted datasets saved in: {CORRUPTED_DIR}")
print(f"Original datasets remain unchanged.")
print(f"Clients rows: {len(tables['clients'])}")
print(f"Accounts rows: {len(tables['accounts'])}")
print(f"Holdings rows: {len(tables['holdings'])}")
