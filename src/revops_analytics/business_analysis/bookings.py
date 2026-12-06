"""Bookings proxy calculations with explicit period and recognition assumptions."""
import pandas as pd


def select_bookings_proxy(
    deals: pd.DataFrame,
    start: str | pd.Timestamp,
    end: str | pd.Timestamp,
) -> pd.DataFrame:
    """Select Closed Won deals whose close_date falls inside the requested period.

    This is a case-specific proxy, not a certified bookings definition.
    """
    frame = deals.copy()
    frame["close_date"] = pd.to_datetime(frame["close_date"], errors="coerce")
    frame["deal_amount"] = pd.to_numeric(frame["deal_amount"], errors="coerce")
    return frame.loc[
        frame["deal_stage"].eq("Closed Won")
        & frame["close_date"].between(pd.Timestamp(start), pd.Timestamp(end))
    ].copy()


def summarize_bookings_proxy(bookings: pd.DataFrame) -> dict[str, float | int]:
    """Summarize the selected bookings proxy at the unique-deal grain."""
    return {
        "deal_count": int(bookings["deal_id"].nunique()),
        "bookings": float(bookings["deal_amount"].sum()),
        "average_ticket": float(bookings["deal_amount"].mean()),
        "median_ticket": float(bookings["deal_amount"].median()),
    }
