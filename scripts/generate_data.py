
import pandas as pd
from pathlib import Path

# Create output folder
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

# 1. Organisations
organisations = pd.DataFrame([
    {"organisation_id": "ORG001", "organisation_name": "Alpha Wealth"},
    {"organisation_id": "ORG002", "organisation_name": "Beta Capital"},
    {"organisation_id": "ORG003", "organisation_name": "Gamma Investments"}
])

# 2. Advisors
advisors = pd.DataFrame([
    {"advisor_id": "ADV001", "organisation_id": "ORG001", "advisor_name": "David"},
    {"advisor_id": "ADV002", "organisation_id": "ORG002", "advisor_name": "Sarah"},
    {"advisor_id": "ADV003", "organisation_id": "ORG003", "advisor_name": "Michael"}
])

# 3. Clients
clients = pd.DataFrame([
    {"client_id": "C001", "organisation_id": "ORG001", "advisor_id": "ADV001", "client_name": "John"},
    {"client_id": "C002", "organisation_id": "ORG001", "advisor_id": "ADV001", "client_name": "Mary"},
    {"client_id": "C003", "organisation_id": "ORG002", "advisor_id": "ADV002", "client_name": "Peter"},
    {"client_id": "C004", "organisation_id": "ORG003", "advisor_id": "ADV003", "client_name": "James"}
])

# 4. Accounts
accounts = pd.DataFrame([
    {"account_id": "ACC001", "organisation_id": "ORG001", "client_id": "C001"},
    {"account_id": "ACC002", "organisation_id": "ORG001", "client_id": "C002"},
    {"account_id": "ACC003", "organisation_id": "ORG002", "client_id": "C003"},
    {"account_id": "ACC004", "organisation_id": "ORG003", "client_id": "C004"}
])

# 5. Portfolios
portfolios = pd.DataFrame([
    {"portfolio_id": "P001", "organisation_id": "ORG001", "account_id": "ACC001"},
    {"portfolio_id": "P002", "organisation_id": "ORG001", "account_id": "ACC002"},
    {"portfolio_id": "P003", "organisation_id": "ORG002", "account_id": "ACC003"},
    {"portfolio_id": "P004", "organisation_id": "ORG003", "account_id": "ACC004"}
])

# 6. Securities
securities = pd.DataFrame([
    {"security_id": "S001", "security_name": "Company A Shares", "security_type": "Equity"},
    {"security_id": "S002", "security_name": "Government Bond", "security_type": "Bond"},
    {"security_id": "S003", "security_name": "Company B Shares", "security_type": "Equity"}
])

# 7. Holdings
holdings = pd.DataFrame([
    {"holding_id": "H001", "organisation_id": "ORG001", "portfolio_id": "P001", "security_id": "S001", "quantity": 100},
    {"holding_id": "H002", "organisation_id": "ORG001", "portfolio_id": "P002", "security_id": "S002", "quantity": 50},
    {"holding_id": "H003", "organisation_id": "ORG002", "portfolio_id": "P003", "security_id": "S003", "quantity": 75},
    {"holding_id": "H004", "organisation_id": "ORG003", "portfolio_id": "P004", "security_id": "S001", "quantity": 120}
])

# 8. Transactions
transactions = pd.DataFrame([
    {"transaction_id": "T001", "organisation_id": "ORG001", "account_id": "ACC001", "amount": 5000},
    {"transaction_id": "T002", "organisation_id": "ORG001", "account_id": "ACC002", "amount": 3000},
    {"transaction_id": "T003", "organisation_id": "ORG002", "account_id": "ACC003", "amount": 7000},
    {"transaction_id": "T004", "organisation_id": "ORG003", "account_id": "ACC004", "amount": 2000}
])

# 9. Trades
trades = pd.DataFrame([
    {"trade_id": "TR001", "organisation_id": "ORG001", "portfolio_id": "P001", "security_id": "S001", "quantity": 10},
    {"trade_id": "TR002", "organisation_id": "ORG001", "portfolio_id": "P002", "security_id": "S002", "quantity": 20},
    {"trade_id": "TR003", "organisation_id": "ORG002", "portfolio_id": "P003", "security_id": "S003", "quantity": 15},
    {"trade_id": "TR004", "organisation_id": "ORG003", "portfolio_id": "P004", "security_id": "S001", "quantity": 5}
])

# 10. Fee schedules
fee_schedules = pd.DataFrame([
    {"fee_id": "F001", "organisation_id": "ORG001", "account_id": "ACC001", "fee_percentage": 1.0},
    {"fee_id": "F002", "organisation_id": "ORG001", "account_id": "ACC002", "fee_percentage": 1.2},
    {"fee_id": "F003", "organisation_id": "ORG002", "account_id": "ACC003", "fee_percentage": 0.8},
    {"fee_id": "F004", "organisation_id": "ORG003", "account_id": "ACC004", "fee_percentage": 1.1}
])

# Store all tables
tables = {
    "organisations": organisations,
    "advisors": advisors,
    "clients": clients,
    "accounts": accounts,
    "portfolios": portfolios,
    "securities": securities,
    "holdings": holdings,
    "transactions": transactions,
    "trades": trades,
    "fee_schedules": fee_schedules
}

for table_name, dataframe in tables.items():
    dataframe.to_csv(DATA_DIR / f"{table_name}.csv", index=False)
    print(f"Generated {table_name}: {len(dataframe)} rows")

print("\nAll 10 datasets generated successfully!")
