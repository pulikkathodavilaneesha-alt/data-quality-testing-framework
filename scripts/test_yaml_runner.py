
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_quality.data_loader import load_all_tables
from data_quality.config_loader import load_all_configs
from data_quality.runner import run_configured_tests
from data_quality.runner import (
    run_configured_tests,
    evaluate_pipeline
)

# Load YAML configurations.
quality_config, tenant_config = load_all_configs(
    PROJECT_ROOT / "configs"
)

# Load corrupted CSV datasets.
tables = load_all_tables(
    PROJECT_ROOT / "data" / "corrupted"
)

# Execute all configured tests.
results = run_configured_tests(
    tables,
    quality_config
)

# Display results without showing raw data.
print("\nDATA QUALITY TEST REPORT")
print("=" * 45)

for result in results:
    print(
        f"Test: {result['test_name']} | "
        f"Table: {result['table']} | "
        f"Status: {result['status']} | "
        f"Severity: {result['severity']} | "
        f"Failed: {result['failed_count']}"
    )

# Display summary.
total_tests = len(results)
passed_tests = sum(
    result["status"] == "PASS" for result in results
)
failed_tests = total_tests - passed_tests
total_failed_records = sum(
    result["failed_count"] for result in results
)
# Evaluate pipeline status.
pipeline_can_continue = evaluate_pipeline(results)

print("\nSUMMARY")
print("=" * 45)
print("Total tests:", total_tests)
print("Passed tests:", passed_tests)
print("Failed tests:", failed_tests)
print("Total failed records:", total_failed_records)
