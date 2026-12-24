
import sys
import os
import argparse
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

load_dotenv(PROJECT_ROOT / ".env")

from data_quality.config_loader import (
    load_yaml_config,
    validate_quality_config
)

from data_quality.runner import (
    run_automatic_tenant_checks,
    run_configured_tests,
    evaluate_pipeline
)

from data_quality.data_source import (
    CsvDataSource,
    ClickHouseDataSource
)


def main():
    parser = argparse.ArgumentParser(
        description="Data Quality Framework CLI Validator"
    )

    parser.add_argument(
        "--config",
        default="configs/data_quality_tests.yaml",
        help="Path to YAML test configuration"
    )

    parser.add_argument(
        "--data-dir",
        default=None,
        help="Path to CSV datasets"
    )

    parser.add_argument(
        "--source",
        choices=["csv", "clickhouse"],
        default="csv",
        help="Select the data source"
    )

    args = parser.parse_args()

    config_path = Path(args.config)

    if not config_path.is_absolute():
        config_path = PROJECT_ROOT / config_path

    quality_config = load_yaml_config(config_path)

    try:
        validate_quality_config(quality_config)
        print("Configuration validation: PASSED")

    except ValueError as error:
        print("Configuration validation: FAILED")
        print(error)
        return 1

    tenant_config_path = (
        PROJECT_ROOT / "configs" / "tenant_rules.yaml"
    )

    tenant_config = load_yaml_config(tenant_config_path)

    print("\nDATA QUALITY CLI VALIDATOR")
    print("=" * 45)

    data_source = None

    try:
        if args.source == "csv":

            configured_data_path = quality_config.get(
                "database", {}
            ).get("data_path")

            if not args.data_dir and not configured_data_path:
                parser.error(
                    "No dataset path provided in YAML or CLI."
                )

            data_path = Path(
                args.data_dir or configured_data_path
            )

            if not data_path.is_absolute():
                data_path = PROJECT_ROOT / data_path

            data_source = CsvDataSource(data_path)

        elif args.source == "clickhouse":

            required_variables = [
                "CLICKHOUSE_HOST",
                "CLICKHOUSE_PASSWORD"
            ]

            missing_variables = [
                variable
                for variable in required_variables
                if not os.getenv(variable)
            ]

            if missing_variables:
                print(
                    "Missing ClickHouse environment variables:",
                    ", ".join(missing_variables)
                )
                return 1

            data_source = ClickHouseDataSource(
                host=os.getenv("CLICKHOUSE_HOST"),
                port=int(
                    os.getenv("CLICKHOUSE_PORT", "8443")
                ),
                username=os.getenv(
                    "CLICKHOUSE_USER", "default"
                ),
                password=os.getenv("CLICKHOUSE_PASSWORD"),
                database=os.getenv(
                    "CLICKHOUSE_DATABASE", "default"
                )
            )

        print(f"Selected data source: {args.source}")

        tables = data_source.load_tables()

        print("Tables loaded:", len(tables))

        results = run_configured_tests(
            tables,
            quality_config
        )

        tenant_results = run_automatic_tenant_checks(
            tables,
            tenant_config
        )

        results.extend(tenant_results)

        for result in results:
            print(
                f"{result['test_name']} | "
                f"{result['status']} | "
                f"{result['severity']} | "
                f"Failed: {result['failed_count']}"
            )

        total_tests = len(results)

        passed = sum(
            result["status"] == "PASS"
            for result in results
        )

        failed = total_tests - passed

        failed_records = sum(
            result["failed_count"]
            for result in results
        )

        print("\nVALIDATION SUMMARY")
        print("=" * 45)
        print("Total tests:", total_tests)
        print("Passed:", passed)
        print("Failed:", failed)
        print("Failed records:", failed_records)

        can_continue = evaluate_pipeline(results)

        if can_continue:
            return 0

        return 1

    except Exception as error:
        print("\nDATA SOURCE OR VALIDATION ERROR")
        print(error)
        return 1

    finally:
        if isinstance(data_source, ClickHouseDataSource):
            data_source.close()


if __name__ == "__main__":
    sys.exit(main())
