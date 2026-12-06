"""Reconstruct a quarter-start forecast cohort and reconcile its outcomes."""
import pandas as pd

CLOSED_STAGES = {"Closed Won", "Closed Lost"}


def latest_snapshot_as_of(
    snapshots: pd.DataFrame,
    as_of: str | pd.Timestamp,
) -> pd.DataFrame:
    """Return each deal's latest available snapshot on or before an as-of date."""
    frame = snapshots.copy()
    frame["snapshot_date"] = pd.to_datetime(frame["snapshot_date"], errors="coerce")
    frame = frame.loc[frame["snapshot_date"].le(pd.Timestamp(as_of))]
    return (
        frame.sort_values(["deal_id", "snapshot_date"])
        .groupby("deal_id", as_index=False, sort=False)
        .tail(1)
        .reset_index(drop=True)
    )


def build_forecast_cohort(
    snapshots: pd.DataFrame,
    forecast_cutoff: str | pd.Timestamp,
    quarter_start: str | pd.Timestamp,
    quarter_end: str | pd.Timestamp,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Build the quarter-start forecast cohort and attach its last quarter-end observation.

    The end observation is not assumed to be fresh. snapshot_age_days makes
    observation staleness explicit.
    """
    start, end = pd.Timestamp(quarter_start), pd.Timestamp(quarter_end)
    baseline = latest_snapshot_as_of(snapshots, forecast_cutoff)
    cohort = baseline.loc[baseline["close_date"].between(start, end)].copy()

    if cohort["deal_id"].duplicated().any():
        raise ValueError("Forecast cohort must contain one baseline row per deal.")

    last_observed = latest_snapshot_as_of(snapshots, end)
    cohort_end = cohort.merge(
        last_observed,
        on="deal_id",
        how="left",
        suffixes=("_baseline", "_last"),
        validate="one_to_one",
    )
    cohort_end["snapshot_age_days"] = (
        end - cohort_end["snapshot_date_last"]
    ).dt.days
    return cohort.reset_index(drop=True), cohort_end


def build_booking_origin_bridge(
    deals: pd.DataFrame,
    forecast_cohort: pd.DataFrame,
    quarter_start: str | pd.Timestamp,
    quarter_end: str | pd.Timestamp,
    forecast_cutoff: str | pd.Timestamp,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split realized Q1 bookings into initially forecast and outside-cohort origins."""
    start, end = pd.Timestamp(quarter_start), pd.Timestamp(quarter_end)
    cutoff = pd.Timestamp(forecast_cutoff)
    frame = deals.copy()
    frame["close_date"] = pd.to_datetime(frame["close_date"], errors="coerce")
    frame["created_date"] = pd.to_datetime(frame["created_date"], errors="coerce")
    frame["deal_amount"] = pd.to_numeric(frame["deal_amount"], errors="coerce")

    actual = frame.loc[
        frame["deal_stage"].eq("Closed Won")
        & frame["close_date"].between(start, end)
    ].copy()
    initial_ids = set(forecast_cohort["deal_id"])
    actual["in_initial_forecast"] = actual["deal_id"].isin(initial_ids)
    actual["forecast_origin"] = actual["in_initial_forecast"].map(
        {True: "Initial Q1 forecast cohort", False: "Outside initial Q1 cohort"}
    )
    actual["created_after_cutoff"] = actual["created_date"].gt(cutoff)

    origin_summary = (
        actual.groupby("forecast_origin", as_index=False)
        .agg(deals=("deal_id", "nunique"), bookings=("deal_amount", "sum"))
    )
    creation_summary = (
        actual.loc[~actual["in_initial_forecast"]]
        .groupby("created_after_cutoff", as_index=False)
        .agg(deals=("deal_id", "nunique"), bookings=("deal_amount", "sum"))
    )
    return actual, origin_summary, creation_summary


def build_q1_cohort_losses(
    deals: pd.DataFrame,
    forecast_cohort: pd.DataFrame,
    quarter_start: str | pd.Timestamp,
    quarter_end: str | pd.Timestamp,
) -> pd.DataFrame:
    """Return initial-cohort deals currently marked Closed Lost with Q1 close_date."""
    start, end = pd.Timestamp(quarter_start), pd.Timestamp(quarter_end)
    baseline_columns = [
        "deal_id", "stage", "forecast_category", "amount", "close_date"
    ]
    baseline = forecast_cohort[baseline_columns].copy()
    baseline = baseline.rename(columns={
        "stage": "stage_at_forecast",
        "forecast_category": "category_at_forecast",
        "amount": "amount_at_forecast",
        "close_date": "close_date_at_forecast",
    })
    current = deals[["deal_id", "deal_stage", "close_date", "deal_amount"]].copy()
    current["close_date"] = pd.to_datetime(current["close_date"], errors="coerce")
    result = baseline.merge(
        current, on="deal_id", how="inner", validate="one_to_one"
    )
    return result.loc[
        result["deal_stage"].eq("Closed Lost")
        & result["close_date"].between(start, end)
    ].copy()


def build_best_case_negotiation_losses(
    deals: pd.DataFrame,
    forecast_cohort: pd.DataFrame,
    quarter_start: str | pd.Timestamp,
    quarter_end: str | pd.Timestamp,
) -> pd.DataFrame:
    """Identify Q1 losses that were Best Case and in Negotiation at forecast cutoff."""
    losses = build_q1_cohort_losses(
        deals, forecast_cohort, quarter_start, quarter_end
    )
    return losses.loc[
        losses["stage_at_forecast"].eq("Negotiation")
        & losses["category_at_forecast"].eq("Best Case")
    ].copy()


def build_open_slippage(
    cohort_at_quarter_end: pd.DataFrame,
    quarter_end: str | pd.Timestamp,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Identify open deals whose last observed close date moved beyond quarter end."""
    end = pd.Timestamp(quarter_end)
    open_deals = cohort_at_quarter_end.loc[
        ~cohort_at_quarter_end["stage_last"].isin(CLOSED_STAGES)
    ].copy()
    slipped = open_deals.loc[open_deals["close_date_last"].gt(end)].copy()
    return open_deals, slipped
