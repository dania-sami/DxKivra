"""Configuration for the KivraFinX demo pipeline."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)
RAW_TRANSACTIONS_FILE = DATA_DIR / "raw_transactions.csv"
JOURNAL_FILE = OUTPUT_DIR / "journal_entries.csv"
CONTROLS_FILE = OUTPUT_DIR / "control_flags.csv"
ANOMALIES_FILE = OUTPUT_DIR / "anomalies.csv"
SUMMARY_REPORT_FILE = OUTPUT_DIR / "summary_report.md"