
from data_quality.assertion_engine import (
    check_unique,
    check_not_null,
    check_tenant_consistency,
    check_tenant_relationship,
    check_organisation_exists
)


def run_configured_tests(tables, quality_config):
    results = []

    test_definitions = quality_config.get("tests", [])

    for test in test_definitions:
        test_name = test.get("name", "unnamed_test")
        table_name = test.get("table")
        test_type = test.get("type")
        column = test.get("column")
        severity = test.get("severity", "ERROR").upper()

        if severity not in ("ERROR", "WARNING"):
            result = {
                "status": "ERROR",
                "message": f"Invalid severity: {severity}",
                "failed_count": 0
            }

        elif table_name not in tables:
            result = {
                "status": "ERROR",
                "message": f"Table '{table_name}' not found.",
                "failed_count": 0
            }

        else:
            dataframe = tables[table_name]

            if test_type == "unique":
                result = check_unique(dataframe, column)

            elif test_type == "not_null":
                result = check_not_null(dataframe, column)

            elif test_type == "tenant_consistency":
                reference_table = test.get("reference_table")
                reference_key = test.get("reference_column")
                reference_tenant = test.get(
                    "reference_tenant_column"
                )

                if reference_table not in tables:
                    result = {
                        "status": "ERROR",
                        "message": (
                            f"Reference table '{reference_table}' "
                            "not found."
                        ),
                        "failed_count": 0
                    }
                else:
                    result = check_tenant_consistency(
                        dataframe,
                        tables[reference_table],
                        reference_key=reference_key,
                        tenant_column=column,
                        reference_tenant_column=reference_tenant
                    )

            else:
                result = {
                    "status": "ERROR",
                    "message": f"Unsupported test type: {test_type}",
                    "failed_count": 0
                }

        results.append({
            "test_name": test_name,
            "table": table_name,
            "severity": severity,
            "status": result["status"],
            "failed_count": result["failed_count"],
            "message": result["message"]
        })

    return results


def evaluate_pipeline(results):
    """Determine whether the pipeline should continue."""

    error_failures = [
        result for result in results
        if result["status"] == "ERROR"
        and result["severity"] == "ERROR"
    ]

    warning_failures = [
        result for result in results
        if result["status"] == "ERROR"
        and result["severity"] == "WARNING"
    ]

    for result in warning_failures:
        print(
            f"WARNING: {result['test_name']} - "
            f"{result['failed_count']} failed records"
        )

    if error_failures:
        print("\nPIPELINE STATUS: HALTED")
        return False

    print("\nPIPELINE STATUS: CONTINUE")
    return True

def run_automatic_tenant_checks(tables, tenant_config):
    """Run automatic tenant and organisation-reference checks."""

    results = []

    tenant_configuration = tenant_config.get(
        "tenant_configuration", {}
    )

    tenant_column = tenant_configuration.get(
        "tenant_column", "organisation_id"
    )

    organisation_table = tenant_configuration.get(
        "organisation_table", "organisations"
    )

    organisation_key = tenant_configuration.get(
        "organisation_primary_key", "organisation_id"
    )

    # Check every tenant table against the organisations table.
    tenant_tables = tenant_config.get("tenant_tables", {})

    for table_name, table_config in tenant_tables.items():
        table_tenant_column = table_config.get(
            "tenant_column", tenant_column
        )

        if table_name not in tables:
            result = {
                "status": "ERROR",
                "message": f"Table '{table_name}' not found.",
                "failed_count": 0
            }

        elif organisation_table not in tables:
            result = {
                "status": "ERROR",
                "message": (
                    f"Organisation table '{organisation_table}' not found."
                ),
                "failed_count": 0
            }

        else:
            result = check_organisation_exists(
                tables[table_name],
                tables[organisation_table],
                tenant_column=table_tenant_column,
                organisation_key=organisation_key
            )

        results.append({
            "test_name": f"auto_organisation_reference_{table_name}",
            "table": table_name,
            "severity": "ERROR",
            "status": result["status"],
            "failed_count": result["failed_count"],
            "message": result["message"]
        })

    # Check relationships between tenant tables.
    relationships = tenant_config.get(
        "tenant_relationships", []
    )

    for relationship in relationships:
        source_table = relationship["source_table"]
        reference_table = relationship["reference_table"]

        if source_table not in tables or reference_table not in tables:
            result = {
                "status": "ERROR",
                "message": "Source or reference table not found.",
                "failed_count": 0
            }
        else:
            result = check_tenant_relationship(
                tables[source_table],
                tables[reference_table],
                source_key=relationship["source_key"],
                reference_key=relationship["reference_key"],
                tenant_column=tenant_column,
                reference_tenant_column=tenant_column
            )

        results.append({
            "test_name": (
                f"auto_tenant_{source_table}_to_{reference_table}"
            ),
            "table": source_table,
            "severity": "ERROR",
            "status": result["status"],
            "failed_count": result["failed_count"],
            "message": result["message"]
        })

    return results