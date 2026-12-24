
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import pandas as pd

from data_quality.runner import run_automatic_tenant_checks


def test_automatic_tenant_checks_pass():
    tables = {
        "organisations": pd.DataFrame({
            "organisation_id": [1, 2]
        }),
        "clients": pd.DataFrame({
            "client_id": [101],
            "advisor_id": [201],
            "organisation_id": [1]
        }),
        "advisors": pd.DataFrame({
            "advisor_id": [201],
            "organisation_id": [1]
        })
    }

    config = {
        "tenant_configuration": {
            "tenant_column": "organisation_id",
            "organisation_table": "organisations",
            "organisation_primary_key": "organisation_id"
        },
        "tenant_tables": {
            "clients": {
                "tenant_column": "organisation_id"
            },
            "advisors": {
                "tenant_column": "organisation_id"
            }
        },
        "tenant_relationships": [
            {
                "source_table": "clients",
                "source_key": "advisor_id",
                "reference_table": "advisors",
                "reference_key": "advisor_id"
            }
        ]
    }

    results = run_automatic_tenant_checks(tables, config)

    assert len(results) == 3
    assert all(result["status"] == "PASS" for result in results)


def test_automatic_tenant_checks_invalid_organisation():
    tables = {
        "organisations": pd.DataFrame({
            "organisation_id": [1, 2]
        }),
        "clients": pd.DataFrame({
            "client_id": [101],
            "organisation_id": [999]
        })
    }

    config = {
        "tenant_configuration": {
            "tenant_column": "organisation_id",
            "organisation_table": "organisations",
            "organisation_primary_key": "organisation_id"
        },
        "tenant_tables": {
            "clients": {
                "tenant_column": "organisation_id"
            }
        },
        "tenant_relationships": []
    }

    results = run_automatic_tenant_checks(tables, config)

    assert results[0]["status"] == "ERROR"
    assert results[0]["failed_count"] == 1


def test_automatic_tenant_checks_missing_table():
    tables = {}

    config = {
        "tenant_configuration": {
            "tenant_column": "organisation_id",
            "organisation_table": "organisations",
            "organisation_primary_key": "organisation_id"
        },
        "tenant_tables": {},
        "tenant_relationships": [
            {
                "source_table": "clients",
                "source_key": "advisor_id",
                "reference_table": "advisors",
                "reference_key": "advisor_id"
            }
        ]
    }

    results = run_automatic_tenant_checks(tables, config)

    assert len(results) == 1
    assert results[0]["status"] == "ERROR"
    assert results[0]["failed_count"] == 0


def test_automatic_tenant_checks_cross_tenant_mismatch():
    tables = {
        "organisations": pd.DataFrame({
            "organisation_id": [1, 2]
        }),
        "clients": pd.DataFrame({
            "client_id": [101],
            "advisor_id": [201],
            "organisation_id": [2]
        }),
        "advisors": pd.DataFrame({
            "advisor_id": [201],
            "organisation_id": [1]
        })
    }

    config = {
        "tenant_configuration": {
            "tenant_column": "organisation_id",
            "organisation_table": "organisations",
            "organisation_primary_key": "organisation_id"
        },
        "tenant_tables": {
            "clients": {
                "tenant_column": "organisation_id"
            },
            "advisors": {
                "tenant_column": "organisation_id"
            }
        },
        "tenant_relationships": [
            {
                "source_table": "clients",
                "source_key": "advisor_id",
                "reference_table": "advisors",
                "reference_key": "advisor_id"
            }
        ]
    }

    results = run_automatic_tenant_checks(tables, config)

    relationship_result = next(
        result for result in results
        if result["test_name"] == "auto_tenant_clients_to_advisors"
    )

    assert relationship_result["status"] == "ERROR"
    assert relationship_result["failed_count"] == 1


def test_warning_failure_allows_pipeline_to_continue():
    from data_quality.runner import evaluate_pipeline

    results = [
        {
            "test_name": "test_warning",
            "status": "ERROR",
            "severity": "WARNING",
            "failed_count": 2,
            "message": "Two records failed."
        }
    ]

    result = evaluate_pipeline(results)

    assert result is True
