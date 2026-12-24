
# System Architecture

## 1. Overview

The Data Quality & Multi-Tenancy Testing Framework follows a modular architecture. It separates data loading, configuration management, validation logic, test execution, and pipeline control.

The framework supports CSV datasets and ClickHouse database tables through a common data-source interface.

## 2. Architecture Components

### Configuration Layer

Location: `configs/`

- `data_quality_tests.yaml`: Defines validation rules, target tables, columns, and severity levels.
- `tenant_rules.yaml`: Defines tenant tables, organisation references, and cross-table relationships.

### Data Source Layer

Location: `src/data_quality/data_source.py`

Provides a common DataSource interface.

Implementations:

- CsvDataSource: Loads datasets from CSV files.
- ClickHouseDataSource: Connects to ClickHouse and loads database tables.

### Data Loading Layer

Location: `src/data_quality/data_loader.py`

Responsible for reading CSV datasets and converting them into pandas DataFrames.

### Assertion Engine

Location: `src/data_quality/assertion_engine.py`

Contains reusable validation functions:

- Unique-value checks.
- Not-null checks.
- Tenant consistency checks.
- Tenant relationship checks.
- Organisation reference checks.

### Configuration Loader

Location: `src/data_quality/config_loader.py`

Loads YAML configurations and validates their structure, required fields, test types, and severity values.

### Test Runner

Location: `src/data_quality/runner.py`

Coordinates configured validation tests and automatic tenant checks.

It also evaluates test results to determine whether the pipeline should continue or halt.

### CLI Validator

Location: `scripts/validate.py`

Provides a command-line interface for selecting the data source, loading configurations, executing validations, displaying summaries, and returning appropriate process exit codes.

## 3. Data Flow

```text
          CSV / ClickHouse
                  |
                  v
             Data Source
                  |
                  v
          Data Loading Layer
                  |
                  v
          Configuration Loader
                  |
                  v
           Assertion Engine
                  |
                  v
             Test Runner
                  |
          +-------+-------+
          |               |
          v               v
    Configured Tests  Tenant Checks
          |               |
          +-------+-------+
                  |
                  v
           Pipeline Evaluator
                  |
          +-------+-------+
          |               |
          v               v
       CONTINUE          HALT
```

## 4. Multi-Tenancy Validation

The framework uses `organisation_id` as the tenant identifier.

It verifies:

- Every tenant record references a valid organisation.
- Related records belong to the same organisation.
- Cross-tenant relationships are detected.
- Missing and invalid tenant references are reported.

The checks cover clients, advisors, accounts, portfolios, holdings, transactions, trades, and fee schedules.

## 5. Pipeline Control

Validation results are evaluated using severity levels.

| Severity | Behaviour |
|---|---|
| ERROR | Halts the pipeline |
| WARNING | Logs a warning and continues |
| PASS | Allows the pipeline to continue |

The CLI returns exit code 1 when ERROR-level failures occur and exit code 0 when the pipeline is allowed to continue.

## 6. Testing Architecture

The pytest suite verifies:

- Assertion-engine functions.
- Configuration validation.
- Automatic tenant checks.
- CLI execution and exit codes.
- ClickHouse connectivity.

The current verified test suite contains 24 passing tests.
