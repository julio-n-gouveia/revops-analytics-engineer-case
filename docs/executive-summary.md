# Innovatech: Executive Summary

**Main finding.** Q1 signals point to a timing and conversion problem, not simply too little pipeline. The opening cohort was mostly early-stage, most realized Q1 bookings came from outside that cohort, and recorded losses clustered in Negotiation. For Q2, gross coverage looks large, but the modeled in-quarter forecast remains below the scenario target.

**Recommended decision.** Recover viable late-stage opportunities and improve buyer-evidence and forecast controls first. Preserve baseline acquisition; reassess incremental spend only after the residual gap is clear.

## 01 | Q1 forecast: the opening cohort was immature

- 85 deals were open and due in Q1 at the December 30, 2024 cutoff; 66 (77.6%) were in Prospecting or Qualification.
- Only eight opening-cohort deals won in Q1. Fourteen wins came from outside the cohort and contributed 663,038 (69.8%) of the 949,347 bookings proxy.
- Historical stage-level rates implied approximately 10.7 wins versus eight observed. Four initial Best Case Negotiation deals were lost, representing 646,220 at cutoff.
- Q1 bookings proxy grew approximately 105% year over year (949,347 vs. 463,147). A forecast miss is not an absolute revenue decline.

## 02 | Funnel conversion: losses cluster in Negotiation

- 100 of 104 observed losses (96.2%) occurred in Negotiation across 650 deals through June 9, 2025.
- 87 of 187 resolved Negotiation exits were wins (46.5%); 97 had no observed exit.
- Prospecting had the longest estimated median duration among completed episodes (21–34 days). Weekly snapshots provide interval bounds, not exact timestamps.
- On June 9, 365 of 445 last-known open deals (82.0%) had not been observed for more than 30 days. Last-known status is not a live pipeline view.

## 03 | Q2 outlook: gross coverage masks a forecast gap

- As of March 31, 76 recent Q2-due deals totaled 4,251,979 (3.18× the hypothetical target); 77.9% of due value was early-stage.
- The conditional forecast is approximately 1,127,401 against a scenario target of 1,335,541: 84.4% attainment and a 208,140 gap.
- The forecast comprises approximately 508,533 from due deals, 358,349 from other existing deals and 260,518 from expected new deals.
- Review 27 recent Proposal/Negotiation deals (16/11; 1,570,256), starting with nine due negotiations. A +15 percentage-point sensitivity adds approximately 235,538 under fixed-value assumptions; it is not a promised uplift.

## Methodology and limitations

**Lineage:** Bronze preserves original inputs; Silver normalizes dates and records quality flags; Gold models deal, deal-week and owner-quarter facts in DuckDB. The evidence base contains 700 deals, 650 with history, 8,321 weekly snapshots, 13 owners and 104 owner-quarter target rows.

**Methods:** Q1 as-of cohort reconstruction; historical stage-conditional within-quarter win rates (Q2–Q4 2024); stage-episode conversion and interval aging; Q2 as-of forecast using historical horizon rates and new-deal contribution; expanding-window backtest with three holdouts.

**Target integrity:** 91 source formulas apply 1.15 to the preceding row, causing progression across owners. The separate 15% per-owner quarterly scenario is unapproved. The CRO-reported Q1 miss of 18% cannot be independently reproduced from the supplied target data.

**Caveats:** bookings use a proxy (Closed Won + reported close date + deal amount); currency is unspecified; weekly snapshots do not provide exact transition timestamps; activity and loss reasons, margin, CAC and capacity are unavailable. Loss concentration and forecast risk are evidence for investigation, not proof of root cause or causal uplift.

[Open the visual executive brief](https://innovatech-executive-summary-en.vercel.app) · [Q1 analysis](business-analysis/q1-forecast-diagnostic.md) · [Funnel & aging](business-analysis/funnel-conversion-stage-aging.md) · [Q2 forecast notebook](../notebooks/06_q2_forecast_action_plan.ipynb) · [Full English repository](https://github.com/julio-n-gouveia/revops-analytics-engineer-case/tree/lean-layer-en)
