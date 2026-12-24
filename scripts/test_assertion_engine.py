import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_quality.data_loader import load_all_tables
from data_quality.assertion_engine import (
    check_unique,
    check_not_null,
    check_tenant_consistency
)

tables = load_all_tables(PROJECT_ROOT / "data" / "corrupted")

# TEST 1: Duplicate client IDs
unique_result = check_unique(tables["clients"], "client_id")
print("TEST 1: UNIQUE CLIENT ID")
print(unique_result)

# TEST 2: Missing organisation ID
null_result = check_not_null(tables["accounts"], "organisation_id")
print("\nTEST 2: REQUIRED ORGANISATION ID")
print(null_result)

# TEST 3: Cross-tenant consistency
tenant_result = check_tenant_consistency(
    tables["holdings"],
    tables["portfolios"],
    reference_key="portfolio_id",
    tenant_column="organisation_id",
    reference_tenant_column="organisation_id"
)
print("\nTEST 3: TENANT CONSISTENCY")
print(tenant_result)
