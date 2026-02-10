"""Data ingestion utilities."""
from pathlib import Path
import pandas as pd


REQUIRED_COLUMNS = [
    "transaction_id",
    "date",
    "customer_id",
    "description",
    "amount",
    "currency",
    "cost_center",
    "gl_hint",
]


def load_transactions(path: Path) -> pd.DataFrame:
    """Load the raw transaction file and perform very light checks.

    Parameters
    ----------
    path:
        Path to the CSV file.

    Returns
    -------
    pandas.DataFrame
        Loaded dataframe with required columns.
    """
    df = pd.read_csv(path)

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Normalise column order for downstream steps
    return df[REQUIRED_COLUMNS].copy()