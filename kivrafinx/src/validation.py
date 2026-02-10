"""Validation and control rules for financial data."""
import pandas as pd


def run_control_checks(df: pd.DataFrame) -> pd.DataFrame:
    """Run simple code-based controls on the transaction data.

    The controls implemented here are intentionally small but realistic:
    * duplicate transaction IDs
    * missing cost centre
    * suspicious negative amounts

    Returns a dataframe where each row is a potential issue.
    """

    issues = []

    # Duplicate transaction IDs
    dup_mask = df.duplicated(subset=["transaction_id"], keep=False)
    for _, row in df[dup_mask].iterrows():
        issues.append(
            {
                "transaction_id": row["transaction_id"],
                "issue_type": "DUPLICATE_TRANSACTION_ID",
                "details": "Transaction ID appears more than once.",
            }
        )

    # Missing cost centre
    missing_cc = df["cost_center"].isna() | (df["cost_center"].astype(str).str.strip() == "")
    for _, row in df[missing_cc].iterrows():
        issues.append(
            {
                "transaction_id": row["transaction_id"],
                "issue_type": "MISSING_COST_CENTER",
                "details": "Cost center is missing.",
            }
        )

    # Negative amounts outside refunds / fees
    neg_mask = (df["amount"] < 0) & ~df["gl_hint"].isin(["REFUND_EXPENSE", "BANK_FEE"])
    for _, row in df[neg_mask].iterrows():
        issues.append(
            {
                "transaction_id": row["transaction_id"],
                "issue_type": "UNEXPECTED_NEGATIVE_AMOUNT",
                "details": f"Negative amount for GL hint {row['gl_hint']}",
            }
        )

    return pd.DataFrame(issues)