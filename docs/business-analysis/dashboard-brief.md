# Dashboard brief: Innovatech Revenue Command Center

Handoff from BA01–03 and LTP. Audience: CRO, managers, sellers. Decision: recover viable existing opportunities and test governance before incremental acquisition. [LTP](../ltp/README.md), [HubSpot blueprint](../ltp/hubspot-blueprint.md), [visual notebook](../../notebooks/07_ltp_revenue_architecture.ipynb).

| Page | Question | Visual/action |
|---|---|---|
| Executive | Why did Q1 miss? | Bookings proxy, bridge, origin of wins |
| Pipeline health | Where do deals stall or disappear? | Observed exits, aging, losses |
| Q2 forecast | On track? | Due/other/new bridge vs scenario target and sensitivity |
| Action center | What first? | Nine due negotiations, then eligible late-stage deals |
| Quality | Which numbers can be trusted? | Freshness, coverage, flags and dictionary |
| LTP/decision | Why this intervention? | Diagnosis/solution EST, trees and blueprint |

Five-minute presentation: three questions, one primary visual each. Detailed dashboard supports exploration rather than presenting every tree in the video.

| Metric | Definition/population | Source |
|---|---|---|
| Q1 bookings proxy | Closed Won with reported close date in Q1, sum deal_amount; 22, 949,347 | Gold fact_deals, NB04 |
| Q1 miss | −18% CRO report; not calculated from invalid denominator | Brief |
| Initial Q1 cohort | Latest open snapshot by Dec 30 with Q1 close date; 85, 4,857,615 | Gold snapshot, NB04 |
| Origin | Cohort 286,309 vs outside 663,038; 69.8% of value | NB04 |
| Quarterly conversion | In-quarter wins / eligible initial population by stage; distinguish retrospective NB04 and observed NB06 definitions | NB04/06 |
| Funnel | Observed exits by stage episode; split next, skip, won, lost, open | NB05 |
| Negotiation | 87/(87+100) = 46.5% among resolved exits; not quarterly probability | NB05 |
| Aging | Episode duration bounds; open duration lower bound at observation | NB05 |
| Freshness | As-of less last snapshot date; 365/445 open >30 days on Jun 9 | NB05/06 |
| Q2 scenario target | Individual Q1 2024 targets × 1.15^5 = 1,335,541; unofficial | Gold targets, NB06 |
| Due | Mar 31 recent open (<=7d), Q2 close date; 76, 4,251,979, 3.18x, 77.9% value early | NB06 |
| Other | Same cutoff and freshness, close date outside Q2; 54, disjoint | NB06 |
| Weighted forecast | Cutoff amount × observed quarterly gain probability by stage and due/other | NB06 |
| New business | Historical mean gain value from new entrants not in initial open cohort: 260,518 | NB06 |
| Forecast Q2 | 508,533 due + 358,349 other + 260,518 new ≈ 1,127,401; 84.4%; gap 208,140 | NB06 |
| Recovery | 27 recent Proposal/Negotiation deals (16/11), 1,570,256 | NB06 |
| Sensitivity | Sum amount × (min(1,p+delta)−p), +15 pp ≈ 235,538 | NB06 |
| Backtest | Expanding window; three holdouts; MAE/WAPE vs historical mean | NB06 |

## Proposed consumption layer

Gold facts/dimensions and notebooks 04–06 define metrics. Never sum amounts across snapshots. Future candidate materializations: forecast_run (run_id, as_of, quarter, model_version, target_scenario, definition_version), forecast_deal (run_id, deal_id, stage, owner, due, freshness, amount, rate, expected_bookings), forecast_summary (run_id, component, value), stage_episode (deal_id, spell_id, stage, time bounds, outcome), decision_queue (run_id, deal_id, priority, reasons, status). These are not existing tables.

Filters: as_of, quarter, stage, category, owner, segment, deal_type, source, region, industry, size where semantically valid. Final dimension attributes may not be historical. Lock Q2 cutoff March 31; BA02 June 9 evidence is diagnostic, not a feature. Exclude 50 August-created deals. Forecast uses first observed Won and reported close date in quarter. Already observed Won before quarter with future close date are excluded from initial open pipeline; 143,297 is a separate additive sensitivity pending Finance validation. Do not mix definitions or change historical series without versioning. Reconcile dashboard totals, filters, joins, cutoffs, denominators with analytical layer.

## Guardrails and acceptance

No approved target, currency, activities, loss reasons, margin, capacity or HubSpot license. Do not assert root cause, ROI or causal improvement; do not rank sellers without mix/sample controls. Do not present stale states as current or create fictional future deals. Adoption, objection, next-step, risk and margin indicators require future instrumentation. Acceptance: one primary visual per question, reconciled cards, visible cutoff/denominator, distinguish facts/hypotheses/scenarios, confirm review-queue eligibility, link to notebooks/trees, authorized access. CRM not deployed in the case.
