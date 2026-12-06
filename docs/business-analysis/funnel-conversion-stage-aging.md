# Funnel Conversion & Stage Aging

## Question and definitions

Where are opportunities lost and where do they remain longest? Grain: continuous deal-stage episode. Separate observed progression, skipped stages, wins, losses and last open observations. Negotiation win rate = Won/(Won+Lost); value = first amount observed in stage; currency unspecified. Weekly snapshots support bounds on duration, not exact timestamps. Incomplete episodes are not losses.

## Coverage

650 deals with history, 8,321 observations, 76 dates, seven-day cadence, 2,041 stage episodes, zero observed regressions. 50 deals without history were created after June 9, 2025. All historical deals start in Prospecting.

| Stage | Entered | Observed exits | Next stage | Skips | Won | Lost | Last open |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prospecting | 650 | 521 | 503 | 12 | 4 | 2 | 129 |
| Qualification | 503 | 399 | 390 | 9 | 0 | 0 | 104 |
| Proposal | 399 | 284 | 272 | 0 | 10 | 2 | 115 |
| Negotiation | 284 | 187 | 0 | 0 | 87 | 100 | 97 |

100/104 observed losses (96.2%) occur in Negotiation. Of 187 resolved exits, 87 won and 100 lost: 46.5% win rate among resolved exits; another 97 have no observed exit.

| Stage | Completed episodes | Median lower–upper | P75 lower–upper |
|---|---:|---|---|
| Prospecting | 521 | 21–34 days | 42–54 days |
| Qualification | 399 | 14–28 days | 28–42 days |
| Proposal | 284 | 14–28 days | 28–42 days |
| Negotiation | 187 | 14–28 days | 21–35 days |

Prospecting has longest estimated median completed duration, a delay signal rather than proof of constraint. Negotiation median bounds are identical for wins and losses (14–28 days).

## Freshness as of June 9, 2025

445 last-known open deals; 365 (82.0%) >30 days stale; 64 (14.4%) within seven days; median age 182 days. Last-known stages cannot represent current pipeline. Open episode duration is only a lower bound at its last observation.

| Segment | Entered | Observed exits | Won | Lost | Open | Resolved win rate |
|---|---:|---:|---:|---:|---:|---:|
| Enterprise | 29 | 19 | 6 | 13 | 10 | 31.6% |
| Mid-Market | 92 | 60 | 33 | 27 | 32 | 55.0% |
| SMB | 112 | 80 | 35 | 45 | 32 | 43.8% |
| Strategic | 51 | 28 | 13 | 15 | 23 | 46.4% |

Descriptive variation, not causality. Small samples; do not rank owners without controlling mix, territory and attribution.

## Q1 connection

At December 30 nine due deals were in Negotiation: four wins, four losses, one without subsequent in-quarter snapshot. Of 85 cohort deals, 77 had at least one Q1 observation and ten exactly March 31; median last-observation age 49 days.

## Conclusion and next test

Negotiation concentrates losses, Prospecting longest completed duration, stale open observations limit visibility. Segment variation and duration alone cannot explain losses. Collect loss reasons, deal mix, source, industry, owner, activity, cadence, SLA, objections and approvals; use LTP to test causal hypotheses. [Notebook 05](../../notebooks/05_funnel_conversion_stage_aging.ipynb), [reusable code](../../src/revops_analytics/business_analysis/funnel.py), [tests](../../tests/test_funnel_analysis.py). The June 9 diagnostic is never a March 31 forecast feature.
