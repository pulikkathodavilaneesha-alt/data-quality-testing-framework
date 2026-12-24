
import yaml
from pathlib import Path


def load_yaml_config(file_path):
    """
    Load a YAML configuration file.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError(
            f"Invalid YAML configuration: {file_path}"
        )

    return config


def load_all_configs(config_dir="configs"):
    """
    Load both data quality and tenant configurations.
    """

    config_dir = Path(config_dir)

    quality_config = load_yaml_config(
        config_dir / "data_quality_tests.yaml"
    )

    tenant_config = load_yaml_config(
        config_dir / "tenant_rules.yaml"
    )

    return quality_config, tenant_config

def validate_quality_config(config):
    """Validate the structure and contents of quality-test YAML."""

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a YAML dictionary.")

    tests = config.get("tests")

    if not isinstance(tests, list) or not tests:
        raise ValueError("Configuration must contain a non-empty tests list.")

    allowed_types = {
        "unique",
        "not_null",
        "tenant_consistency"
    }

    allowed_severities = {
        "ERROR",
        "WARNING"
    }

    errors = []

    for index, test in enumerate(tests, start=1):

        if not isinstance(test, dict):
            errors.append(f"Test {index} must be a dictionary.")
            continue

        for field in ["name", "table", "type"]:
            if not test.get(field):
                errors.append(
                    f"Test {index}: missing required field '{field}'."
                )

        test_type = test.get("type")

        if test_type not in allowed_types:
            errors.append(
                f"Test {index}: unsupported test type '{test_type}'."
            )

        severity = test.get("severity", "ERROR")

        if not isinstance(severity, str) or severity.upper() not in allowed_severities:
            errors.append(
                f"Test {index}: invalid severity '{severity}'."
            )

        if test_type in ("unique", "not_null"):
            if not test.get("column"):
                errors.append(
                    f"Test {index}: '{test_type}' requires a column."
                )

        if test_type == "tenant_consistency":
            required_fields = [
                "column",
                "reference_table",
                "reference_column",
                "reference_tenant_column"
            ]

            for field in required_fields:
                if not test.get(field):
                    errors.append(
                        f"Test {index}: tenant_consistency requires '{field}'."
                    )

    if errors:
        raise ValueError(
            "Configuration validation failed:\n- "
            + "\n- ".join(errors)
        )

    return True
