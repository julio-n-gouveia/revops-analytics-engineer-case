# RevOps Analytics Engineer Case Study

English-language review edition for Lean Layer | Innovatech.

## Executive answer

1. **Q1 forecast:** the initial cohort was immature: 66/85 opportunities were in Prospecting or Qualification; eight won during Q1 versus approximately 10.7 expected from historical stage-level rates. Four Best Case negotiations worth 646,220 at the cutoff were lost. The reported 18% miss cannot be independently reconciled with the raw target.
2. **Commercial flow:** Negotiation accounted for 100/104 observed losses; 87 of 187 resolved Negotiation exits were won (46.5%). Prospecting had the longest estimated median completed-stage duration (21–34 days). Loss causes require operational evidence.
3. **Q2:** as of March 31, 2025, 76 recent due deals total 4,251,979 (3.18x hypothetical target), 77.9% of value early stage. Conditional forecast 1,127,401 versus hypothetical target 1,335,541 (84.4%; gap 208,140). Review 27 recent late-stage deals, starting with nine due negotiations. Preserve baseline acquisition and reassess the residual gap before increasing investment.

Read the [visual executive summary](docs/executive-summary.html) first, or review its [Markdown source](docs/executive-summary.md). The detailed evidence follows below. Q2 is a reconstructed historical forecast, not a current pipeline.

## Reproducible data model and analysis

| Notebook | Purpose |
|---|---|
| [01 Data profiling and quality](notebooks/01_data_profiling_quality.ipynb) | Source grain, quality tests, transformations and eligibility |
| [02 DuckDB modeling](notebooks/02_duckdb_modeling.ipynb) | Bronze/Silver views, source reconciliation |
| [03 Gold modeling](notebooks/03_gold_modeling.ipynb) | Facts, dimensions, keys, grain and measure validation |
| [04 Q1 forecast diagnostic](notebooks/04_business_analysis.ipynb) | Initial cohort, win origin, slippage, stage calibration and counterfactuals |
| [05 Funnel and stage aging](notebooks/05_funnel_conversion_stage_aging.ipynb) | Observed transitions, completed-stage bounds and freshness |
| [06 Q2 forecast and action plan](notebooks/06_q2_forecast_action_plan.ipynb) | As-of forecast, hypothetical target, backtest and sensitivity |
| [07 Logical Thinking Process](notebooks/07_ltp_revenue_architecture.ipynb) | Ten diagrams from canonical specifications |

[Architecture](docs/architecture.md) · [Gold contract](models/gold/README.md) · [Q1 diagnostic](docs/business-analysis/q1-forecast-diagnostic.md) · [Funnel diagnostic](docs/business-analysis/funnel-conversion-stage-aging.md) · [Dashboard metric contract](docs/business-analysis/dashboard-brief.md) · [LTP](docs/ltp/README.md) · [HubSpot implementation proposal](docs/ltp/hubspot-blueprint.md).

## Run

Install dependencies with `python -m pip install -r requirements.txt`. Run `python -m pytest -q`. Execute notebooks 01–07 in order from the repository root or the notebooks directory. GitHub Actions validates the notebooks and warehouse. Raw inputs are preserved; DuckDB is generated locally.

## Scope and assumptions

- Bronze retains source representation, Silver normalizes and flags, Gold models facts and dimensions. No official booking, currency or target semantics are certified.
- Bookings retrospective proxy: Closed Won + reported close date in quarter + deal amount. Q2 training instead requires first observed Won and reported close date in the quarter. Two deals already observed Won by March 31 have Q2 close dates (143,297); recognizing them in Q2 would yield a simple additive sensitivity of 95.1% attainment and 64,843 gap, not a recalibrated forecast.
- Source target formula compounds across rows. Scenario: 15% per owner per quarter, unapproved; do not claim official attainment.
- Weekly snapshots are observations, not exact event timestamps. Unresolved or stale deals are not automatically losses. Later diagnostic observations are excluded from prospective forecasting features.
- Root cause H2 and HubSpot changes are proposed, not verified or deployed. Forecast and sensitivity do not establish intervention effects. The case supplies no cost, margin, capacity or loss-reason data.

This English review edition preserves source values and computational logic. Refer to the original `main` branch for Portuguese material and source history.
