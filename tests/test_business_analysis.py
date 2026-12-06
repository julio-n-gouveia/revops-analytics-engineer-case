from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from revops_analytics.io import load_business_analysis_inputs
from revops_analytics.business_analysis import (
    build_booking_origin_bridge,
    build_best_case_negotiation_losses,
    build_forecast_cohort,
    build_open_slippage,
    build_q1_cohort_losses,
    select_bookings_proxy,
    summarize_bookings_proxy,
)

START = "2025-01-01"
END = "2025-03-31"
CUTOFF = "2024-12-30"


def inputs():
    return load_business_analysis_inputs(ROOT)


def test_q1_bookings_proxy_reconciles_to_case_source():
    data = inputs()
    q1 = summarize_bookings_proxy(select_bookings_proxy(data["meta"], START, END))
    assert q1["deal_count"] == 22
    assert q1["bookings"] == 949347


def test_q1_2024_comparison_is_reproducible():
    data = inputs()
    q1_2024 = summarize_bookings_proxy(
        select_bookings_proxy(data["meta"], "2024-01-01", "2024-03-31")
    )
    assert q1_2024["deal_count"] == 6
    assert q1_2024["bookings"] == 463147


def test_initial_forecast_cohort_and_stage_mix():
    data = inputs()
    cohort, cohort_end = build_forecast_cohort(
        data["snapshots"], CUTOFF, START, END
    )
    assert cohort["deal_id"].nunique() == 85
    assert cohort["amount"].sum() == 4857615
    assert cohort["forecast_category"].value_counts().to_dict() == {
        "Pipeline": 66, "Best Case": 19
    }
    assert cohort["stage"].isin(["Prospecting", "Qualification"]).sum() == 66
    assert len(cohort_end) == 85


def test_booking_origin_bridge_reconciles_all_q1_actuals():
    data = inputs()
    cohort, _ = build_forecast_cohort(data["snapshots"], CUTOFF, START, END)
    actual, origin, creation = build_booking_origin_bridge(
        data["meta"], cohort, START, END, CUTOFF
    )
    by_origin = origin.set_index("forecast_origin")
    assert actual["deal_id"].nunique() == 22
    assert by_origin.loc["Initial Q1 forecast cohort", "deals"] == 8
    assert by_origin.loc["Initial Q1 forecast cohort", "bookings"] == 286309
    assert by_origin.loc["Outside initial Q1 cohort", "deals"] == 14
    assert by_origin.loc["Outside initial Q1 cohort", "bookings"] == 663038
    by_creation = creation.set_index("created_after_cutoff")
    assert by_creation.loc[True, "deals"] == 10
    assert by_creation.loc[True, "bookings"] == 452038
    assert by_creation.loc[False, "deals"] == 4
    assert by_creation.loc[False, "bookings"] == 211000


def test_forecast_risk_signals_and_slippage():
    data = inputs()
    cohort, cohort_end = build_forecast_cohort(
        data["snapshots"], CUTOFF, START, END
    )
    losses = build_q1_cohort_losses(data["meta"], cohort, START, END)
    best_case_losses = build_best_case_negotiation_losses(
        data["meta"], cohort, START, END
    )
    open_deals, slipped = build_open_slippage(cohort_end, END)

    assert len(losses) == 7
    assert losses["amount_at_forecast"].sum() == 735157
    assert len(best_case_losses) == 4
    assert best_case_losses["amount_at_forecast"].sum() == 646220
    assert len(open_deals) == 69
    assert len(slipped) == 7
    assert slipped["amount_baseline"].sum() == 305564
    assert slipped["amount_last"].sum() == 295542
    assert cohort_end["snapshot_date_last"].eq(pd.Timestamp(END)).sum() == 10
    assert cohort_end["snapshot_age_days"].median() == 49
    assert cohort_end["snapshot_age_days"].max() == 91
