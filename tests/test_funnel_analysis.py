from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from revops_analytics.io import load_business_analysis_inputs
from revops_analytics.business_analysis.funnel import (
    build_stage_episodes,
    summarize_stage_flow,
    summarize_stage_aging,
    summarize_open_stage_freshness,
    summarize_negotiation_by_segment,
)


def analysis():
    data = load_business_analysis_inputs(ROOT)
    episodes = build_stage_episodes(data["snapshots"], data["meta"], data["owners"])
    return data, episodes


def test_snapshot_population_and_stage_episodes_reconcile():
    data, episodes = analysis()
    assert data["snapshots"].deal_id.nunique() == 650
    assert len(data["snapshots"]) == 8321
    assert len(episodes) == 2041
    assert episodes.groupby("stage").deal_id.nunique().to_dict() == {
        "Prospecting": 650,
        "Qualification": 503,
        "Proposal": 399,
        "Negotiation": 284,
        "Closed Won": 101,
        "Closed Lost": 104,
    }


def test_observed_stage_flow_reconciles_and_negotiation_is_main_loss_stage():
    _, episodes = analysis()
    flow = summarize_stage_flow(episodes).set_index("stage")
    assert flow.loc["Prospecting", "entered_opportunities"] == 650
    assert flow.loc["Prospecting", "observed_exits"] == 521
    assert flow.loc["Prospecting", "direct_next_stage"] == 503
    assert flow.loc["Prospecting", "skipped_ahead"] == 12
    assert flow.loc["Prospecting", "closed_won"] == 4
    assert flow.loc["Prospecting", "closed_lost"] == 2
    assert flow.loc["Qualification", "entered_opportunities"] == 503
    assert flow.loc["Qualification", "direct_next_stage"] == 390
    assert flow.loc["Qualification", "skipped_ahead"] == 9
    assert flow.loc["Proposal", "entered_opportunities"] == 399
    assert flow.loc["Proposal", "direct_next_stage"] == 272
    assert flow.loc["Proposal", "closed_won"] == 10
    assert flow.loc["Proposal", "closed_lost"] == 2
    assert flow.loc["Negotiation", "entered_opportunities"] == 284
    assert flow.loc["Negotiation", "closed_won"] == 87
    assert flow.loc["Negotiation", "closed_lost"] == 100
    assert flow.loc["Negotiation", "last_observed_here"] == 97
    assert int(flow.closed_lost.sum()) == 104
    assert int(flow.closed_won.sum()) == 101


def test_no_observed_stage_regressions_and_weekly_snapshot_cadence():
    data, episodes = analysis()
    snapshots = data["snapshots"].sort_values(["deal_id", "snapshot_date"]).copy()
    gaps = snapshots.groupby("deal_id").snapshot_date.diff().dropna().dt.days
    assert gaps.eq(7).all()
    assert episodes.exit_type.eq("regressed").sum() == 0


def test_stage_aging_uses_interval_bounds():
    _, episodes = analysis()
    aging = summarize_stage_aging(episodes).set_index("stage")
    assert aging.loc["Prospecting", "completed_episodes"] == 521
    assert aging.loc["Prospecting", "median_lower_days"] == 21
    assert aging.loc["Prospecting", "median_upper_days"] == 34
    assert aging.loc["Prospecting", "p75_lower_days"] == 42
    assert aging.loc["Prospecting", "p75_upper_days"] == 54
    assert aging.loc["Negotiation", "completed_episodes"] == 187
    assert aging.loc["Negotiation", "median_lower_days"] == 14
    assert aging.loc["Negotiation", "median_upper_days"] == 28


def test_open_stage_freshness_is_reported_separately_from_completed_aging():
    _, episodes = analysis()
    by_stage, overall = summarize_open_stage_freshness(episodes)
    assert overall["last_observed_open_opportunities"] == 445
    assert overall["stale_over_30_days"] == 365
    assert overall["fresh_within_7_days"] == 64
    assert overall["median_snapshot_staleness_days"] == 182
    assert by_stage.opportunities.sum() == 445


def test_negotiation_segment_rates_use_resolved_exits_only():
    _, episodes = analysis()
    segment = summarize_negotiation_by_segment(episodes).set_index("segment")
    assert segment.loc["Enterprise", "observed_exits"] == 19
    assert round(segment.loc["Enterprise", "win_rate_among_resolved_exits_pct"], 1) == 31.6
    assert segment.loc["Mid-Market", "observed_exits"] == 60
    assert round(segment.loc["Mid-Market", "win_rate_among_resolved_exits_pct"], 1) == 55.0
    assert segment.loc["SMB", "observed_exits"] == 80
    assert round(segment.loc["SMB", "win_rate_among_resolved_exits_pct"], 1) == 43.8
    assert segment.loc["Strategic", "observed_exits"] == 28
    assert round(segment.loc["Strategic", "win_rate_among_resolved_exits_pct"], 1) == 46.4
