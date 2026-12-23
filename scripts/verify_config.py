
import yaml
from pathlib import Path

config_dir = Path("configs")

files = [
    "data_quality_tests.yaml",
    "tenant_rules.yaml"
]

for filename in files:
    file_path = config_dir / filename

    with open(file_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    print(f"\nFile: {filename}")
    print("YAML loaded successfully!")
    print("Top-level keys:", list(config.keys()))

print("\nAll configuration files verified.")
