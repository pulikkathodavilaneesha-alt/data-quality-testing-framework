
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_quality.data_loader import load_all_tables
from data_quality.config_loader import load_all_configs
from data_quality.runner import run_automatic_tenant_checks

quality_config, tenant_config = load_all_configs(
    PROJECT_ROOT / "configs"
)

tables = load_all_tables(
    PROJECT_ROOT / "data" / "corrupted"
)

results = run_automatic_tenant_checks(
    tables,
    tenant_config
)

print("\nAUTOMATIC TENANT VALIDATION REPORT")
print("=" * 50)

for result in results:
    print(
        f"{result['test_name']} | "
        f"{result['status']} | "
        f"Failed: {result['failed_count']}"
    )

print("\nTotal relationship checks:", len(results))
print(
    "Failed relationship checks:",
    sum(result["status"] == "ERROR" for result in results)
)
