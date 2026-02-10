"""Very small anomaly detection module using IsolationForest."""
import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_amount_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df.copy()

    model = IsolationForest(random_state=42, contamination=0.15)
    model.fit(df[["amount"]])

    df = df.copy()
    df["anomaly_score"] = model.decision_function(df[["amount"]])
    df["is_anomaly"] = model.predict(df[["amount"]]) == -1

    return df[df["is_anomaly"]].copy()