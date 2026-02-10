"""Command-line entry point for the KivraFinX demo."""
from pathlib import Path
from datetime import datetime

import pandas as pd

from .config import (
    RAW_TRANSACTIONS_FILE,
    JOURNAL_FILE,
    CONTROLS_FILE,
    ANOMALIES_FILE,
    SUMMARY_REPORT_FILE,
)
from .ingest import load_transactions
from .validation import run_control_checks
from .journal import to_journal
from .anomaly import detect_amount_anomalies


def run_pipeline() -> None:
    print(f"[KivraFinX] Loading data from {RAW_TRANSACTIONS_FILE}...")
    tx = load_transactions(RAW_TRANSACTIONS_FILE)

    print("[KivraFinX] Running code-based controls...")
    controls = run_control_checks(tx)
    controls.to_csv(CONTROLS_FILE, index=False)
    print(f"[KivraFinX] Controls written to {CONTROLS_FILE} ({len(controls)} potential issues).")

    print("[KivraFinX] Generating journal entries...")
    journal = to_journal(tx)
    journal.to_csv(JOURNAL_FILE, index=False)
    print(f"[KivraFinX] Journal written to {JOURNAL_FILE} ({len(journal)} rows).")

    print("[KivraFinX] Detecting amount anomalies with IsolationForest...")
    anomalies = detect_amount_anomalies(tx)
    anomalies.to_csv(ANOMALIES_FILE, index=False)
    print(f"[KivraFinX] Anomalies written to {ANOMALIES_FILE} ({len(anomalies)} flagged).")

    print("[KivraFinX] Creating markdown summary report...")
    _write_summary(tx, controls, journal, anomalies)
    print(f"[KivraFinX] Summary report written to {SUMMARY_REPORT_FILE}.")
    print("[KivraFinX] Demo pipeline finished.")


def _write_summary(
    tx: pd.DataFrame,
    controls: pd.DataFrame,
    journal: pd.DataFrame,
    anomalies: pd.DataFrame,
) -> None:
    total_amount = tx["amount"].sum()
    revenue_amount = tx.loc[tx["amount"] > 0, "amount"].sum()
    refund_amount = tx.loc[tx["amount"] < 0, "amount"].sum()

    by_cost_center = (
        journal.groupby("cost_center")["credit"].sum().reset_index().sort_values("credit", ascending=False)
    )

    lines = [
        "# KivraFinX – Demo Month-end Close Summary",
        "",
        f"Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "## High-level figures",
        f"* Number of raw transactions: **{len(tx)}**",
        f"* Total signed amount: **{total_amount:,.2f}** SEK",
        f"* Gross positive revenue: **{revenue_amount:,.2f}** SEK",
        f"* Refunds / fees (negative amounts): **{refund_amount:,.2f}** SEK",
        "",
        "## Code-based controls",
        f"* Potential issues flagged: **{len(controls)}**",
    ]

    if not controls.empty:
        lines.append("*Top 5 control flags:*")
        for _, row in controls.head(5).iterrows():
            lines.append(f"  * {row['transaction_id']}: {row['issue_type']} – {row['details']}")
    else:
        lines.append("No control issues were detected in this sample.")

    lines.extend(
        [
            "",
            "## Amount anomalies (IsolationForest)",
            f"* Transactions flagged as unusual: **{len(anomalies)}**",
        ]
    )

    if not anomalies.empty:
        for _, row in anomalies.sort_values("anomaly_score").head(5).iterrows():
            lines.append(
                f"  * {row['transaction_id']} – {row['description']} "
                f"(amount {row['amount']:,.2f} SEK, score {row['anomaly_score']:.3f})"
            )

    lines.extend(
        [
            "",
            "## Revenue by cost centre (credits)",
        ]
    )

    for _, row in by_cost_center.iterrows():
        lines.append(f"* {row['cost_center']}: **{row['credit']:,.2f}** SEK")

    SUMMARY_REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    run_pipeline()