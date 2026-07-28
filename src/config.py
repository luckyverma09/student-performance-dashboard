from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA = PROJECT_ROOT / "data" / "raw" / "student_performance.csv"

PROCESSED_DATA = PROJECT_ROOT / "data" / "processed"

CHARTS_DIR = PROJECT_ROOT / "outputs" / "charts"

REPORTS_DIR = PROJECT_ROOT / "outputs" / "reports"