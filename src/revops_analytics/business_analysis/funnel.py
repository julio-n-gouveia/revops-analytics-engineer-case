"""Observed funnel progression and stage-aging estimates from weekly snapshots.

The module treats each distinct deal-stage episode as one unit. A stage duration
is interval-censored because entry and exit occur between weekly observations.
"""
import pandas as pd

STAGE_ORDER = [
    "Prospecting", "Qualification", "Proposal", "Negotiation",
    "Closed Won", "Closed Lost",
]
TERMINAL_STAGES = {"Closed Won", "Closed Lost"}
STAGE_RANK = {stage: index for index, stage in enumerate(STAGE_ORDER)}


def build_stage_episodes(snapshots, deals, owners=None):
    """Create one row per contiguous deal-stage episode.

    Prospecting entry is bounded by created_date and its first snapshot.
    Later-stage entry is bounded by the previous-stage last snapshot and the
    first snapshot in the current stage. Exit is bounded by the last snapshot
    in the current stage and the first snapshot in the next stage.
    """
    required_snap = {"deal_id", "snapshot_date", "stage", "amount", "owner_id"}
    required_deals = {"deal_id", "created_date"}
    if missing := required_snap.difference(snapshots.columns):
        raise ValueError(f"Snapshot columns missing: {sorted(missing)}")
    if missing := required_deals.difference(deals.columns):
        raise ValueError(f"Deal columns missing: {sorted(missing)}")

    frame = snapshots.copy()
    frame["snapshot_date"] = pd.to_datetime(frame["snapshot_date"], errors="coerce")
    frame["amount"] = pd.to_numeric(frame["amount"], errors="coerce")
    if frame[["deal_id", "snapshot_date", "stage"]].isna().any().any():
        raise ValueError("Snapshot keys, dates and stages must be populated.")
    if frame.duplicated(["deal_id", "snapshot_date"]).any():
        raise ValueError("Duplicate deal_id + snapshot_date records found.")
    unknown = set(frame["stage"].dropna().unique()).difference(STAGE_RANK)
    if unknown:
        raise ValueError(f"Unmapped stage values: {sorted(unknown)}")

    frame = frame.sort_values(["deal_id", "snapshot_date"]).reset_index(drop=True)
    previous_stage = frame.groupby("deal_id", sort=False)["stage"].shift()
    frame["new_episode"] = frame["stage"].ne(previous_stage)
    frame["episode_no"] = frame.groupby("deal_id", sort=False)["new_episode"].cumsum()

    episodes = (
        frame.groupby(["deal_id", "episode_no"], as_index=False, sort=False)
        .agg(
            stage=("stage", "first"),
            first_snapshot=("snapshot_date", "min"),
            last_snapshot=("snapshot_date", "max"),
            snapshots_in_stage=("snapshot_date", "size"),
            owner_id=("owner_id", "first"),
            amount_at_stage_entry=("amount", "first"),
            amount_at_stage_exit=("amount", "last"),
        )
        .sort_values(["deal_id", "episode_no"])
        .reset_index(drop=True)
    )
    episodes["previous_stage"] = episodes.groupby("deal_id", sort=False)["stage"].shift()
    episodes["next_stage"] = episodes.groupby("deal_id", sort=False)["stage"].shift(-1)
    episodes["previous_stage_last_snapshot"] = (
        episodes.groupby("deal_id", sort=False)["last_snapshot"].shift()
    )
    episodes["next_stage_first_snapshot"] = (
        episodes.groupby("deal_id", sort=False)["first_snapshot"].shift(-1)
    )

    deal_columns = [
        column for column in [
            "deal_id", "created_date", "deal_stage", "deal_amount",
            "account_industry", "account_region", "account_size",
            "deal_source", "deal_type", "deal_order_type",
        ] if column in deals.columns
    ]
    deal_frame = deals[deal_columns].copy()
    deal_frame["created_date"] = pd.to_datetime(deal_frame["created_date"], errors="coerce")
    if deal_frame["deal_id"].duplicated().any():
        raise ValueError("Deal metadata must contain one row per deal_id.")
    episodes = episodes.merge(
        deal_frame, on="deal_id", how="left", validate="many_to_one"
    )

    episodes["stage_rank"] = episodes["stage"].map(STAGE_RANK)
    episodes["next_stage_rank"] = episodes["next_stage"].map(STAGE_RANK)
    episodes["is_terminal"] = episodes["stage"].isin(TERMINAL_STAGES)
    episodes["is_right_censored"] = (
        episodes["next_stage"].isna() & ~episodes["is_terminal"]
    )

    def classify(row):
        next_stage = row["next_stage"]
        if pd.isna(next_stage):
            return "terminal" if row["is_terminal"] else "still_open"
        if next_stage == "Closed Won":
            return "closed_won"
        if next_stage == "Closed Lost":
            return "closed_lost"
        if row["next_stage_rank"] < row["stage_rank"]:
            return "regressed"
        if row["next_stage_rank"] == row["stage_rank"] + 1:
            return "direct_next"
        if row["next_stage_rank"] > row["stage_rank"] + 1:
            return "skipped_ahead"
        return "same_or_unmapped"

    episodes["exit_type"] = episodes.apply(classify, axis=1)
    episodes["duration_lower_days"] = float("nan")
    episodes["duration_upper_days"] = float("nan")
    prospecting = episodes["stage"].eq("Prospecting")
    completed = episodes["next_stage"].notna() & ~episodes["is_terminal"]
    open_stage = episodes["is_right_censored"]

    # Prospecting entry lies between creation and the first observed snapshot.
    mask = prospecting & (completed | open_stage)
    episodes.loc[mask, "duration_lower_days"] = (
        episodes.loc[mask, "last_snapshot"] - episodes.loc[mask, "first_snapshot"]
    ).dt.days
    episodes.loc[prospecting & completed, "duration_upper_days"] = (
        episodes.loc[prospecting & completed, "next_stage_first_snapshot"]
        - episodes.loc[prospecting & completed, "created_date"]
    ).dt.days
    episodes.loc[prospecting & open_stage, "duration_upper_days"] = (
        episodes.loc[prospecting & open_stage, "last_snapshot"]
        - episodes.loc[prospecting & open_stage, "created_date"]
    ).dt.days

    # Later-stage entry lies between the previous-stage and current-stage snapshots.
    later = ~prospecting
    mask = later & (completed | open_stage)
    episodes.loc[mask, "duration_lower_days"] = (
        episodes.loc[mask, "last_snapshot"] - episodes.loc[mask, "first_snapshot"]
    ).dt.days
    episodes.loc[later & completed, "duration_upper_days"] = (
        episodes.loc[later & completed, "next_stage_first_snapshot"]
        - episodes.loc[later & completed, "previous_stage_last_snapshot"]
    ).dt.days
    episodes.loc[later & open_stage, "duration_upper_days"] = (
        episodes.loc[later & open_stage, "last_snapshot"]
        - episodes.loc[later & open_stage, "previous_stage_last_snapshot"]
    ).dt.days

    checked = completed | open_stage
    if (episodes.loc[checked, "duration_lower_days"] < 0).any():
        raise ValueError("Negative lower duration bound detected.")
    if (
        episodes.loc[checked, "duration_upper_days"]
        < episodes.loc[checked, "duration_lower_days"]
    ).any():
        raise ValueError("Duration upper bound is below lower bound.")
    episodes["duration_midpoint_days"] = (
        episodes["duration_lower_days"] + episodes["duration_upper_days"]
    ) / 2

    if owners is not None and not owners.empty:
        owner_columns = [c for c in ["owner_id", "segment"] if c in owners.columns]
        if len(owner_columns) == 2:
            owner_map = owners[owner_columns].drop_duplicates()
            if owner_map["owner_id"].duplicated().any():
                raise ValueError("Owners must contain one segment per owner_id.")
            episodes = episodes.merge(
                owner_map, on="owner_id", how="left", validate="many_to_one"
            )
    return episodes.reset_index(drop=True)


def summarize_stage_flow(episodes):
    """Summarize distinct deal outcomes from each non-terminal stage."""
    rows = []
    for stage in STAGE_ORDER[:-2]:
        frame = episodes.loc[episodes["stage"].eq(stage)].copy()
        if frame.empty:
            continue
        exits = frame["next_stage"].notna()
        advanced = frame["exit_type"].isin(["direct_next", "skipped_ahead", "closed_won"])
        total_value = frame["amount_at_stage_entry"].sum(min_count=1)
        advanced_value = frame.loc[advanced, "amount_at_stage_entry"].sum(min_count=1)
        lost_value = frame.loc[frame["exit_type"].eq("closed_lost"), "amount_at_stage_entry"].sum(min_count=1)
        open_value = frame.loc[frame["exit_type"].eq("still_open"), "amount_at_stage_entry"].sum(min_count=1)
        resolved = frame["exit_type"].isin(["closed_won", "closed_lost"]).sum()
        rows.append({
            "stage": stage,
            "entered_opportunities": frame["deal_id"].nunique(),
            "observed_exits": int(exits.sum()),
            "last_observed_here": int(frame["exit_type"].eq("still_open").sum()),
            "direct_next_stage": int(frame["exit_type"].eq("direct_next").sum()),
            "skipped_ahead": int(frame["exit_type"].eq("skipped_ahead").sum()),
            "closed_won": int(frame["exit_type"].eq("closed_won").sum()),
            "closed_lost": int(frame["exit_type"].eq("closed_lost").sum()),
            "regressed": int(frame["exit_type"].eq("regressed").sum()),
            "advanced_or_won": int(advanced.sum()),
            "progression_rate_among_exits_pct": (
                100 * advanced.sum() / exits.sum() if exits.sum() else float("nan")
            ),
            "win_rate_among_resolved_exits_pct": (
                100 * frame["exit_type"].eq("closed_won").sum() / resolved
                if resolved else float("nan")
            ),
            "stage_entry_value": total_value,
            "value_advanced_or_won_pct": (
                100 * advanced_value / total_value
                if pd.notna(total_value) and total_value else float("nan")
            ),
            "value_lost_pct": (
                100 * lost_value / total_value
                if pd.notna(total_value) and total_value else float("nan")
            ),
            "value_last_observed_open_pct": (
                100 * open_value / total_value
                if pd.notna(total_value) and total_value else float("nan")
            ),
        })
    return pd.DataFrame(rows)


def summarize_stage_aging(episodes):
    """Summarize interval-censored duration for stages with an observed exit.

    Open/right-censored episodes are excluded and must be reviewed separately.
    """
    rows = []
    for stage in STAGE_ORDER[:-2]:
        frame = episodes.loc[
            episodes["stage"].eq(stage) & episodes["next_stage"].notna()
        ].copy()
        if frame.empty:
            continue
        rows.append({
            "stage": stage,
            "completed_episodes": frame["deal_id"].nunique(),
            "median_lower_days": frame["duration_lower_days"].median(),
            "median_upper_days": frame["duration_upper_days"].median(),
            "median_midpoint_days": frame["duration_midpoint_days"].median(),
            "p75_lower_days": frame["duration_lower_days"].quantile(.75),
            "p75_upper_days": frame["duration_upper_days"].quantile(.75),
            "p75_midpoint_days": frame["duration_midpoint_days"].quantile(.75),
        })
    return pd.DataFrame(rows)


def summarize_open_stage_freshness(episodes, snapshot_cutoff=None):
    """Describe last-observed open stage episodes and their snapshot freshness."""
    frame = episodes.loc[episodes["is_right_censored"]].copy()
    cutoff = pd.Timestamp(snapshot_cutoff) if snapshot_cutoff is not None else episodes["last_snapshot"].max()
    frame["snapshot_staleness_days"] = (cutoff - frame["last_snapshot"]).dt.days
    rows = []
    for stage in STAGE_ORDER[:-2]:
        group = frame.loc[frame["stage"].eq(stage)]
        if group.empty:
            continue
        rows.append({
            "last_observed_stage": stage,
            "opportunities": group["deal_id"].nunique(),
            "median_age_lower_days": group["duration_lower_days"].median(),
            "median_age_upper_days": group["duration_upper_days"].median(),
            "median_snapshot_staleness_days": group["snapshot_staleness_days"].median(),
            "stale_over_30_days": int(group["snapshot_staleness_days"].gt(30).sum()),
            "fresh_within_7_days": int(group["snapshot_staleness_days"].le(7).sum()),
        })
    overall = {
        "last_observed_open_opportunities": frame["deal_id"].nunique(),
        "snapshot_cutoff": cutoff,
        "median_snapshot_staleness_days": frame["snapshot_staleness_days"].median(),
        "stale_over_30_days": int(frame["snapshot_staleness_days"].gt(30).sum()),
        "fresh_within_7_days": int(frame["snapshot_staleness_days"].le(7).sum()),
    }
    return pd.DataFrame(rows), overall


def summarize_negotiation_by_segment(episodes):
    """Compare Negotiation outcomes by segment; unresolved deals are not in win rate."""
    if "segment" not in episodes.columns:
        raise ValueError("Owner segment is required for this summary.")
    frame = episodes.loc[episodes["stage"].eq("Negotiation")].copy()
    rows = []
    for segment, group in frame.groupby("segment", dropna=False):
        won = int(group["exit_type"].eq("closed_won").sum())
        lost = int(group["exit_type"].eq("closed_lost").sum())
        rows.append({
            "segment": segment if pd.notna(segment) else "Unclassified",
            "entered_negotiation": group["deal_id"].nunique(),
            "observed_exits": int(group["next_stage"].notna().sum()),
            "closed_won": won,
            "closed_lost": lost,
            "last_observed_open": int(group["exit_type"].eq("still_open").sum()),
            "win_rate_among_resolved_exits_pct": 100 * won / (won + lost) if won + lost else float("nan"),
            "stage_entry_value_won": group.loc[group["exit_type"].eq("closed_won"), "amount_at_stage_entry"].sum(),
            "stage_entry_value_lost": group.loc[group["exit_type"].eq("closed_lost"), "amount_at_stage_entry"].sum(),
            "stage_entry_value_open": group.loc[group["exit_type"].eq("still_open"), "amount_at_stage_entry"].sum(),
        })
    return pd.DataFrame(rows).sort_values("segment").reset_index(drop=True)


def summarize_negotiation_by_owner(episodes):
    """Return owner-level Negotiation outcomes for diagnosis, not rep ranking."""
    frame = episodes.loc[episodes["stage"].eq("Negotiation")].copy()
    rows = []
    for owner, group in frame.groupby("owner_id"):
        won = int(group["exit_type"].eq("closed_won").sum())
        lost = int(group["exit_type"].eq("closed_lost").sum())
        rows.append({
            "owner_id": owner,
            "segment": group["segment"].iloc[0] if "segment" in group.columns else None,
            "entered_negotiation": group["deal_id"].nunique(),
            "observed_exits": int(group["next_stage"].notna().sum()),
            "closed_won": won,
            "closed_lost": lost,
            "last_observed_open": int(group["exit_type"].eq("still_open").sum()),
            "win_rate_among_resolved_exits_pct": 100 * won / (won + lost) if won + lost else float("nan"),
        })
    return pd.DataFrame(rows).sort_values("owner_id").reset_index(drop=True)
