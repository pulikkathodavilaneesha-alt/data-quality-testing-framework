
# Data Quality Framework — Operational Runbook

## 1. Purpose

This runbook describes how to operate the Data Quality & Multi-Tenancy Testing Framework, investigate validation failures, and verify pipeline recovery.

## 2. Prerequisites

Before running the framework, ensure that:

- Python 3.12 or a compatible version is installed.
- Project dependencies are installed.
- The virtual environment is activated.
- YAML configuration files are available.
- CSV datasets or a reachable ClickHouse service are available.
- ClickHouse credentials are configured in `.env` when using ClickHouse.

## 3. Running Validation

### CSV source

```powershell
python scripts/validate.py --source csv
```

### ClickHouse source

```powershell
python scripts/validate.py --source clickhouse
```

## 4. Understanding Validation Results

Each test reports:

- Test name.
- Validation status.
- Severity.
- Number of failed records.

Possible outcomes:

| Status | Meaning |
|---|---|
| PASS | Validation succeeded |
| ERROR | Validation failed |
| WARNING | Failure is logged without stopping the pipeline |

## 5. Incident Response — ERROR

When an ERROR-level test fails:

1. Review the failed test name.
2. Identify the affected table and validation rule.
3. Check the relevant YAML configuration.
4. Investigate the source dataset or database.
5. Correct the underlying data issue through an approved process.
6. Rerun the validation.
7. Confirm that the pipeline reports CONTINUE.

Do not bypass ERROR checks merely to allow a pipeline to proceed.

## 6. Incident Response — WARNING

When a WARNING-level test fails:

1. Review the warning message.
2. Identify the affected validation rule.
3. Assess the impact of the issue.
4. Record the issue for investigation.
5. Correct the data when appropriate.
6. Rerun the validation to confirm the result.

WARNING failures do not stop the pipeline.

## 7. Multi-Tenancy Failures

When a tenant validation fails:

1. Identify the affected source and reference tables.
2. Check the relevant organisation identifiers.
3. Verify that the referenced record exists.
4. Confirm that both records belong to the same organisation.
5. Correct the invalid relationship using an approved process.
6. Rerun the validation.

Never resolve a tenant mismatch by silently changing tenant ownership.

## 8. ClickHouse Connection Troubleshooting

If ClickHouse validation fails:

1. Confirm that the ClickHouse service is running.
2. Verify the host and port in `.env`.
3. Check the username and password.
4. Confirm that secure connectivity is configured.
5. Run the connection test:

```powershell
python tests/test_clickhouse_connection.py
```

6. Retry validation after resolving the connection issue.

Never share database passwords or commit `.env` to GitHub.

## 9. Pipeline Recovery Verification

After correcting an issue, run:

```powershell
python scripts/validate.py --source csv
```

Or:

```powershell
python scripts/validate.py --source clickhouse
```

A successful recovery should show:

```text
VALIDATION SUMMARY
PIPELINE STATUS: CONTINUE
```

## 10. Full Test Suite

Run all automated tests:

```powershell
python -m pytest tests -v
```

The current verified baseline is 24 passing tests.

## 11. Exit Codes

| Exit code | Meaning |
|---|---|
| 0 | Validation allows pipeline continuation |
| 1 | ERROR-level validation failure or execution error |

## 12. Security Guidelines

- Use synthetic data for demonstrations.
- Store credentials in environment variables.
- Do not commit `.env`.
- Do not expose raw sensitive records in validation logs.
- Follow approved procedures when correcting production data.
