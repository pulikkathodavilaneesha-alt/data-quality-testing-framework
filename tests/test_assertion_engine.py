import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import pandas as pd

from data_quality.assertion_engine import (
    check_unique,
    check_not_null,
    check_tenant_consistency,
    check_organisation_exists
)


def test_unique_pass():
    df = pd.DataFrame({"client_id": [1, 2, 3]})
    result = check_unique(df, "client_id")
    assert result["status"] == "PASS"


def test_unique_fail():
    df = pd.DataFrame({"client_id": [1, 2, 2]})
    result = check_unique(df, "client_id")
    assert result["status"] == "ERROR"
    assert result["failed_count"] == 2


def test_not_null_pass():
    df = pd.DataFrame({"organisation_id": [1, 2, 3]})
    result = check_not_null(df, "organisation_id")
    assert result["status"] == "PASS"


def test_not_null_fail():
    df = pd.DataFrame({"organisation_id": [1, None, 3]})
    result = check_not_null(df, "organisation_id")
    assert result["status"] == "ERROR"
    assert result["failed_count"] == 1


def test_tenant_consistency_pass():
    holdings = pd.DataFrame({
        "portfolio_id": [101, 102],
        "organisation_id": [1, 2]
    })

    portfolios = pd.DataFrame({
        "portfolio_id": [101, 102],
        "organisation_id": [1, 2]
    })

    result = check_tenant_consistency(
        holdings,
        portfolios,
        "portfolio_id",
        "organisation_id",
        "organisation_id"
    )

    assert result["status"] == "PASS"


def test_tenant_consistency_fail():
    holdings = pd.DataFrame({
        "portfolio_id": [101],
        "organisation_id": [2]
    })

    portfolios = pd.DataFrame({
        "portfolio_id": [101],
        "organisation_id": [1]
    })

    result = check_tenant_consistency(
        holdings,
        portfolios,
        "portfolio_id",
        "organisation_id",
        "organisation_id"
    )

    assert result["status"] == "ERROR"
    assert result["failed_count"] == 1

def test_tenant_relationship_duplicate_reference_keys():
    from data_quality.assertion_engine import check_tenant_relationship

    source = pd.DataFrame({
        "client_id": [101],
        "organisation_id": [1]
    })

    reference = pd.DataFrame({
        "client_id": [101, 101],
        "organisation_id": [1, 1]
    })

    result = check_tenant_relationship(
        source,
        reference,
        source_key="client_id",
        reference_key="client_id"
    )

    assert result["status"] == "ERROR"
    assert result["failed_count"] == 2
    assert result["message"] == "Duplicate reference keys detected."

def test_organisation_exists_pass():
    data = pd.DataFrame({
        "organisation_id": [1, 2, 3]
    })

    organisations = pd.DataFrame({
        "organisation_id": [1, 2, 3]
    })

    result = check_organisation_exists(data, organisations)

    assert result["status"] == "PASS"
    assert result["failed_count"] == 0


def test_organisation_exists_invalid_id():
    data = pd.DataFrame({
        "organisation_id": [1, 999]
    })

    organisations = pd.DataFrame({
        "organisation_id": [1, 2, 3]
    })

    result = check_organisation_exists(data, organisations)

    assert result["status"] == "ERROR"
    assert result["failed_count"] == 1


def test_organisation_exists_missing_id():
    data = pd.DataFrame({
        "organisation_id": [1, None, 3]
    })

    organisations = pd.DataFrame({
        "organisation_id": [1, 2, 3]
    })

    result = check_organisation_exists(data, organisations)

    assert result["status"] == "ERROR"
    assert result["failed_count"] == 1


def test_organisation_exists_missing_column():
    data = pd.DataFrame({
        "client_id": [101, 102]
    })

    organisations = pd.DataFrame({
        "organisation_id": [1, 2]
    })

    result = check_organisation_exists(data, organisations)

    assert result["status"] == "ERROR"
    assert result["failed_count"] == 0