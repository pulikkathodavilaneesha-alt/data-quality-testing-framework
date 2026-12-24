
import sys
from pathlib import Path

# Add the project root to Python's search path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_quality.config_loader import load_all_configs


quality_config, tenant_config = load_all_configs()

print("Data quality configuration loaded!")
print("Number of tests:", len(quality_config["tests"]))

print("\nTenant configuration loaded!")
print(
    "Number of tenant tables:",
    len(tenant_config["tenant_tables"])
)

print("\nConfiguration loader working successfully!")
