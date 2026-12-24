
# Data Quality & Multi-Tenancy Testing Framework

A Python-based data quality and testing framework designed to validate structured datasets, detect data corruption, enforce multi-tenant data isolation, and prevent invalid data from moving through data pipelines.

## 1. Project Overview

This project implements a reusable data quality framework for financial-platform-style datasets.

It supports CSV and ClickHouse data sources, configurable YAML-based validation rules, automated tenant consistency checks, and pipeline execution control based on test severity.

The framework uses synthetic datasets containing intentionally introduced data-quality issues to demonstrate its break-and-catch capabilities.

## 2. Key Features

- YAML-based data quality test configuration.
- Unique-value validation.
- Required-field and null validation.
- Tenant consistency validation.
- Automatic organisation-reference validation.
- Cross-tenant relationship validation.
- CSV and ClickHouse data-source support.
- Configurable ERROR and WARNING severity levels.
- CLI-based validation with pipeline exit codes.
- Unit and integration testing using pytest.
- Summary-based validation output without displaying raw data records.

## 3. Technology Stack

- Python 3.12
- Pandas
- PyYAML
- ClickHouse
- clickhouse-connect
- python-dotenv
- pytest

## 4. Project Structure

```text
data-quality-testing-framework/
│
├── configs/
│   ├── data_quality_tests.yaml
│   └── tenant_rules.yaml
│
├── data/
│   ├── original/
│   └── corrupted/
│
├── docs/
│
├── scripts/
│   ├── validate.py
│   ├── introduce_errors.py
│   ├── load_csv_to_clickhouse.py
│   ├── verify_clickhouse_schema.py
│   ├── verify_clickhouse_data.py
│   └── test_clickhouse_connection.py
│
├── src/
│   └── data_quality/
│       ├── assertion_engine.py
│       ├── config_loader.py
│       ├── data_loader.py
│       ├── data_source.py
│       └── runner.py
│
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd data-quality-testing-framework
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 6. ClickHouse Configuration

Create a `.env` file in the project root.

Configure the following variables:

```env
CLICKHOUSE_HOST=your-clickhouse-host
CLICKHOUSE_PORT=8443
CLICKHOUSE_USER=default
CLICKHOUSE_PASSWORD=your-password
CLICKHOUSE_DATABASE=default
```

Use your own ClickHouse credentials.

Never commit `.env` or expose database credentials in GitHub.

## 7. Running the Framework

### Validate CSV datasets

```bash
python scripts/validate.py --source csv
```

### Validate ClickHouse datasets

```bash
python scripts/validate.py --source clickhouse
```

The validator loads the selected source, executes configured tests, performs automatic tenant checks, and evaluates whether the pipeline should continue.

## 8. Validation Rules

The framework currently supports:

| Validation | Purpose |
|---|---|
| unique | Detect duplicate identifiers |
| not_null | Detect missing required values |
| tenant_consistency | Detect tenant mismatches |
| Organisation reference | Verify valid organisation IDs |
| Tenant relationships | Verify cross-table tenant isolation |

Rules are defined in YAML configuration files under `configs/`.

## 9. Break-and-Catch Demonstration

Three synthetic data-quality issues are introduced into the corrupted CSV datasets:

1. Duplicate client identifiers.
2. Missing organisation identifiers in account records.
3. Cross-tenant inconsistency in holdings records.

The automatic tenant checks also detect invalid organisation references and cross-tenant relationships.

### Demonstration results

**Corrupted CSV dataset**

- Tables loaded: 10
- Tests executed: 18
- Passed: 9
- Failed: 9
- Failed records: 11
- Pipeline status: HALTED

**Clean ClickHouse dataset**

- Tables loaded: 10
- Tests executed: 18
- Passed: 18
- Failed: 0
- Failed records: 0
- Pipeline status: CONTINUE

## 10. Running Tests

Run the complete test suite:

```bash
python -m pytest tests -v
```

The verified test suite currently contains 24 passing tests, including assertion-engine, configuration, tenant, CLI, and ClickHouse connection tests.

## 11. Pipeline Execution Behaviour

- ERROR: Failed validation stops the pipeline and returns exit code 1.
- WARNING: Failed validation logs a warning but allows the pipeline to continue.
- PASS: Validation succeeds and the pipeline can continue.

## 12. Security and Data Handling

- Uses synthetic test datasets.
- Keeps database credentials in environment variables.
- Excludes `.env` and virtual-environment files from version control.
- Displays validation counts and summaries rather than raw failed records.

## 13. Future Enhancements

- Additional validation rules.
- More database integrations.
- Automated CI/CD pipeline integration.
- HTML validation reports.
- Configurable notification and alerting mechanisms.

## 14. Project Purpose

This project demonstrates practical data engineering skills in data validation, automated testing, database integration, configuration management, multi-tenancy enforcement, and data pipeline reliability.
