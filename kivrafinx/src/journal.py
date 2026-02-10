"""Generate simple journal entries from transactional data."""
import pandas as pd


JOURNAL_RULES = {
    "OPERATING_REVENUE": {"debit": "Accounts receivable", "credit": "Subscription revenue"},
    "ENTERPRISE_REVENUE": {"debit": "Accounts receivable", "credit": "Enterprise revenue"},
    "REFUND_EXPENSE": {"debit": "Refunds and adjustments", "credit": "Accounts payable"},
    "BANK_FEE": {"debit": "Bank fees", "credit": "Cash"},
    "ONBOARDING_REVENUE": {"debit": "Accounts receivable", "credit": "Onboarding revenue"},
}


def to_journal(df: pd.DataFrame) -> pd.DataFrame:
    """Transform a transaction table into a very small journal table.

    Each transaction becomes two rows: one debit and one credit.
    """
    journal_rows = []

    for _, tx in df.iterrows():
        rule = JOURNAL_RULES.get(tx["gl_hint"]) or {
            "debit": "Suspense account",
            "credit": "Suspense account",
        }

        amount = float(tx["amount"])

        # Debit
        journal_rows.append(
            {
                "transaction_id": tx["transaction_id"],
                "date": tx["date"],
                "account": rule["debit"],
                "debit": max(amount, 0.0),
                "credit": max(-amount, 0.0),
                "cost_center": tx["cost_center"],
            }
        )
        # Credit
        journal_rows.append(
            {
                "transaction_id": tx["transaction_id"],
                "date": tx["date"],
                "account": rule["credit"],
                "debit": max(-amount, 0.0),
                "credit": max(amount, 0.0),
                "cost_center": tx["cost_center"],
            }
        )

    journal_df = pd.DataFrame(journal_rows)
    return journal_df