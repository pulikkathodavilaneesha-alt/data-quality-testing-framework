
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_quality.config_loader import (
    load_all_configs,
    validate_quality_config
)


def test_valid_quality_config():
    quality_config, tenant_config = load_all_configs(
        PROJECT_ROOT / "configs"
    )

    assert validate_quality_config(quality_config) is True


def test_missing_tests_section():
    config = {}

    with pytest.raises(ValueError):
        validate_quality_config(config)


def test_unsupported_test_type():
    config = {
        "tests": [
            {
                "name": "invalid_test",
                "table": "clients",
                "type": "invalid_type",
                "severity": "ERROR"
            }
        ]
    }

    with pytest.raises(ValueError):
        validate_quality_config(config)


def test_invalid_severity():
    config = {
        "tests": [
            {
                "name": "invalid_severity",
                "table": "clients",
                "type": "unique",
                "column": "client_id",
                "severity": "CRITICAL"
            }
        ]
    }

    with pytest.raises(ValueError):
        validate_quality_config(config)


def test_missing_required_column():
    config = {
        "tests": [
            {
                "name": "missing_column",
                "table": "clients",
                "type": "unique",
                "severity": "ERROR"
            }
        ]
    }

    with pytest.raises(ValueError):
        validate_quality_config(config)
