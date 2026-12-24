
def check_unique(dataframe, column):
    """Check whether a column contains duplicate values."""

    if column not in dataframe.columns:
        return {
            "status": "ERROR",
            "message": f"Column '{column}' not found.",
            "failed_count": 0
        }

    duplicate_count = int(
        dataframe[column].duplicated(keep=False).sum()
    )

    if duplicate_count > 0:
        return {
            "status": "ERROR",
            "message": f"Uniqueness check failed for '{column}'.",
            "failed_count": duplicate_count
        }

    return {
        "status": "PASS",
        "message": f"Column '{column}' contains unique values.",
        "failed_count": 0
    }


def check_not_null(dataframe, column):
    """Check whether a required column contains missing values."""

    if column not in dataframe.columns:
        return {
            "status": "ERROR",
            "message": f"Column '{column}' not found.",
            "failed_count": 0
        }

    missing_count = int(dataframe[column].isna().sum())

    if missing_count > 0:
        return {
            "status": "ERROR",
            "message": f"Missing values found in '{column}'.",
            "failed_count": missing_count
        }

    return {
        "status": "PASS",
        "message": f"Column '{column}' has no missing values.",
        "failed_count": 0
    }


def check_tenant_consistency(
    dataframe,
    reference_dataframe,
    reference_key,
    tenant_column,
    reference_tenant_column
):
    """Check whether source and reference records belong to the same tenant."""

    required_source = [reference_key, tenant_column]
    required_reference = [reference_key, reference_tenant_column]

    for column in required_source:
        if column not in dataframe.columns:
            return {
                "status": "ERROR",
                "message": f"Source column '{column}' not found.",
                "failed_count": 0
            }

    for column in required_reference:
        if column not in reference_dataframe.columns:
            return {
                "status": "ERROR",
                "message": f"Reference column '{column}' not found.",
                "failed_count": 0
            }

    # Give the reference tenant column a unique name.
    reference = reference_dataframe[
        required_reference
    ].rename(
        columns={
            reference_tenant_column: "_reference_tenant"
        }
    )

    # Match source records with their referenced records.
    merged = dataframe.merge(
        reference,
        on=reference_key,
        how="left",
        indicator=True
    )

    # Detect missing references and tenant mismatches.
    mismatch_count = int(
        (
            (merged["_merge"] != "both")
            | (
                merged[tenant_column]
                != merged["_reference_tenant"]
            )
        ).sum()
    )

    if mismatch_count > 0:
        return {
            "status": "ERROR",
            "message": "Cross-tenant inconsistency detected.",
            "failed_count": mismatch_count
        }

    return {
        "status": "PASS",
        "message": "Tenant consistency check passed.",
        "failed_count": 0
    }


def check_tenant_relationship(
    source_dataframe,
    reference_dataframe,
    source_key,
    reference_key,
    tenant_column="organisation_id",
    reference_tenant_column="organisation_id"
):
    """Check that related records belong to the same organisation."""

    required_source = [source_key, tenant_column]
    required_reference = [reference_key, reference_tenant_column]

    for column in required_source:
        if column not in source_dataframe.columns:
            return {
                "status": "ERROR",
                "message": f"Source column '{column}' not found.",
                "failed_count": 0
            }

    for column in required_reference:
        if column not in reference_dataframe.columns:
            return {
                "status": "ERROR",
                "message": f"Reference column '{column}' not found.",
                "failed_count": 0
            }

    # Reject duplicate reference keys.
    duplicate_reference_count = int(
        reference_dataframe[reference_key]
        .duplicated(keep=False)
        .sum()
    )

    if duplicate_reference_count > 0:
        return {
            "status": "ERROR",
            "message": "Duplicate reference keys detected.",
            "failed_count": duplicate_reference_count
        }

    reference = reference_dataframe[required_reference].copy()

    reference = reference.rename(columns={
        reference_key: "_reference_key",
        reference_tenant_column: "_reference_tenant"
    })

    source = source_dataframe[required_source].copy()

    source = source.rename(columns={
        source_key: "_source_key"
    })

    merged = source.merge(
        reference,
        left_on="_source_key",
        right_on="_reference_key",
        how="left",
        indicator=True
    )

    failed_count = int(
        (
            (merged["_merge"] != "both")
            | (
                merged[tenant_column]
                != merged["_reference_tenant"]
            )
        ).sum()
    )

    if failed_count > 0:
        return {
            "status": "ERROR",
            "message": "Tenant relationship check failed.",
            "failed_count": failed_count
        }

    return {
        "status": "PASS",
        "message": "Tenant relationship check passed.",
        "failed_count": 0
    }
def check_organisation_exists(
    dataframe,
    organisations_dataframe,
    tenant_column="organisation_id",
    organisation_key="organisation_id"
):
    """Check that every tenant organisation ID exists."""

    if tenant_column not in dataframe.columns:
        return {
            "status": "ERROR",
            "message": f"Missing tenant column: {tenant_column}",
            "failed_count": 0
        }

    if organisation_key not in organisations_dataframe.columns:
        return {
            "status": "ERROR",
            "message": f"Missing organisation key: {organisation_key}",
            "failed_count": 0
        }

    valid_ids = set(
        organisations_dataframe[organisation_key].dropna()
    )

    invalid_count = (
        dataframe[tenant_column].isna()
        | ~dataframe[tenant_column].isin(valid_ids)
    ).sum()

    if invalid_count > 0:
        return {
            "status": "ERROR",
            "message": "Invalid or missing organisation references detected.",
            "failed_count": int(invalid_count)
        }

    return {
        "status": "PASS",
        "message": "All organisation references are valid.",
        "failed_count": 0
    }