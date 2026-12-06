"""Project paths and shared analysis-period constants."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
BRONZE_DIR = DATA_DIR / "bronze"
SILVER_DIR = DATA_DIR / "silver"
WAREHOUSE_DIR = DATA_DIR / "warehouse"

Q1_2025_START = "2025-01-01"
Q1_2025_END = "2025-03-31"
Q1_2025_FORECAST_CUTOFF = "2024-12-30"
