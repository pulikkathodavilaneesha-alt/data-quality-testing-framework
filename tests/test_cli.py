
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = PROJECT_ROOT / "scripts" / "validate.py"


def run_validator(*args):
    return subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            *args
        ],
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT
    )


def test_cli_error_failure_returns_exit_code_1():
    result = run_validator("--source", "csv")

    assert result.returncode == 1
    assert "PIPELINE STATUS: HALTED" in result.stdout


def test_cli_clean_clickhouse_returns_exit_code_0():
    result = run_validator("--source", "clickhouse")

    assert result.returncode == 0
    assert "PIPELINE STATUS: CONTINUE" in result.stdout
