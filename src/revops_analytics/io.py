"""Read-only loading helpers for the business-analysis layer."""
from pathlib import Path
import pandas as pd

from .config import PROJECT_ROOT


def load_business_analysis_inputs(project_root: Path | str | None = None) -> dict[str, pd.DataFrame]:
    """Load the minimum Bronze/Silver inputs needed for Q1 forecast analysis.

    Source files are read without modifying them. Date and numeric conversion
    happens in memory only.
    """
    root = Path(project_root) if project_root is not None else PROJECT_ROOT

    meta = pd.read_csv(root / "data/bronze/deals_meta.csv")
    targets = pd.read_csv(root / "data/bronze/targets.csv")
    snapshots = pd.read_csv(root / "data/silver/deals_snapshot_temporal.csv")

    for column in ("created_date", "close_date"):
        meta[column] = pd.to_datetime(meta[column], errors="coerce")
    for column in ("snapshot_date", "close_date", "close_date_raw"):
        if column in snapshots.columns:
            snapshots[column] = pd.to_datetime(snapshots[column], errors="coerce")

    meta["deal_amount"] = pd.to_numeric(meta["deal_amount"], errors="coerce")
    snapshots["amount"] = pd.to_numeric(snapshots["amount"], errors="coerce")
    targets["target_amount"] = pd.to_numeric(targets["target_amount"], errors="coerce")

    return {
        "root": root,
        "meta": meta,
        "targets": targets,
        "snapshots": snapshots,
    }
