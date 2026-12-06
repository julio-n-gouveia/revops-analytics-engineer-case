# Technical blueprint: Revenue Intelligence & Execution in HubSpot

**Proposal, not implementation.** Reference architecture: Sales Hub Professional; verify edition limits, permissions, sandbox and integrations. Neither HubSpot use by Innovatech nor its license is confirmed. Scope acquisition to Closed Won. IDs and fields are candidates; preserve existing properties and automations after audit. Publish no credentials or personal data.

## 1. Technical PRT: contracts, dependencies and acceptance

| IO | Obstacle | Verifiable acceptance | Proposed owner | Prerequisite |
|---|---|---|---|---|
| IO-T01 | Separate history and divergent IDs | Unique external key, stage/owner mapping, counts/values reconciled, incremental ingestion and rerun tested | Data/RevOps | Access, sponsor, license, security |
| IO-T02 | No buying evidence/risk contract | Dictionary and write authority approved; types, nulls, timestamps, values and permissions tested | RevOps/Sales | T01 |
| IO-T03 | Stage criteria unverified | RFI by route approved; UI, API, imports and workflows tested; exceptions audited | Sales manager/RevOps | T02 |
| IO-T04 | Risk not observable | Aging, slippage, missing evidence and freshness indicators tested; versioned score; unknowns separate | Data/RevOps | T02 |
| IO-T05 | Late intervention | Unique tasks per event, reevaluation/cancellation, alerts and logs; no inappropriate active tasks on closed deals | RevOps | T03/T04 |
| IO-T06 | Unapproved targets and forecast | Finance approves booking/target; native and analytical forecasts aligned by window, currency, cohort; error/bias monitored | CRO/Finance/Data | T01/T03 |
| IO-T07 | Uncertain adoption and capacity | Playbooks and roles approved, training and usage sampled, capacity protected | Enablement | T03 |
| IO-T08 | Side effects | Pilot accepted, monitoring and rollback tested, acquisition/margin/capacity protected | Sponsor/RevOps | T05/T06/T07 |

Review 27 late-stage deals immediately after reconciling status and access. Do not wait for full deployment. Technical PRT does not replace causal validation of H2.

## 2. Integration and data ownership

- HubSpot Deals → Gold fact_deals; snapshots and change events → fact_pipeline_snapshot; owners → dim_owner; approved targets → fact_targets. CRM objects and temporal facts differ in grain.
- Map external IDs, never assume synthetic deal_id is native. Use stable pipeline/stage IDs, map associations and owners, preserve sales routes. Do not import historical case records as live deals.
- Read APIs with least privilege; paginate, capture updated_at/property history if available; incremental extraction with overlapping windows and checkpoints. Webhooks when supported plus periodic snapshots/reconciliation for delays and failures. Separate observed, event and ingestion timestamps. Validate backfill; no invented historical dates.
- Immutable Bronze payload/metadata; normalized Silver types, IDs, flags, timezone and quality; dimensional Gold contracts and aggregates. DuckDB/SQL/Python are the case stack; production may need shared storage/warehouse and reliable orchestration. n8n is a candidate, not mandatory.
- Idempotent write-back only to authorized analytical properties, keyed by deal/version/period/as_of. Check freshness and differences before write; readback and logs. Never automatically overwrite amount, close date, stage, native probability or seller notes. Bounded retries, rate-limit backoff, error queue, alerts and rollback. Secret vault, access and retention policy.

## 3. Proposed data contract

| Field | Type/unit | Authority | Meaning |
|---|---|---|---|
| revops_deal_id | unique text if supported | integration | external key, not replacement for native ID |
| revops_health_score | 0–100 | rules | higher = higher risk; not probability |
| revops_win_probability | decimal 0–1 | analytical model | P(observed gain within horizon); document display format |
| revops_expected_bookings | numeric | model | cutoff amount × probability; approved currency |
| revops_forecast_period | YYYY-Qn text | model | target period |
| revops_risk_reason | multi-enum | rules | flagged risks, not proven causes |
| revops_slippage_count | integer | history | close date extension across consecutive open observations |
| revops_model_version | text | model | rules/calibration version |
| revops_last_evaluation | UTC datetime | model | calculation as_of, not deal update date |
| revops_data_status | enum | integration | current / stale / incomplete / unevaluated |
| situation, pain, impact, critical event, decision maker, criteria/process | text/enum/date/association | seller | SPICED, approved stage minima |
| next step/date/evidence/barrier/loss reason | native where available, supplemental otherwise | seller/manager | buying evidence and action plan; explicit unknown |

Reuse native ID, stage, owner, amount, date, activities and stage time where possible. Add fields only for real gaps. Verify API types and property IDs in portal. Warehouse snapshots/versioning remain necessary.

## 4. Pipeline governance (RFI)

Keep case stage names pending Sales validation. Seller actions are not buyer progress. R = required on route, F = factual, I = inspectable; candidates not approved.

| Stage | Action | Proposed exit evidence | Record |
|---|---|---|---|
| Prospecting | Investigate fit/contact | Buyer agrees to explore need | associated response/activity |
| Qualification | Diagnose situation/impact | Buyer confirms problem and evaluation intent | SPICED + confirmation |
| Proposal | Present solution and impact | Buyer confirms evaluation, criteria and next steps | proposal + acknowledgement/meeting |
| Negotiation | Resolve barriers | Formal buying commitment | document/acceptance per booking contract |
| Closed Won | Record sale | Approved booking event | contract/order ID or accepted proof |
| Closed Lost | Close when applicable | Reason and context documented | native reason + evidence, unknown explicit |

Validate entry/exit, skips, regressions, reopenings, exceptions and new/upsell/cross-sell routes. Test conditional properties and pipeline rules across write channels; if universal enforcement unavailable, audit/alert. Do not auto-progress solely from email, score or completed task.

## 5. Deal Health and forecasting

Risk MVP: high aging 25; repeated slippage 25; missing next step 20; unidentified decision maker 15; open critical objection 15. Illustrative uncalibrated weights. Candidate thresholds <30, 30–69, >=70. Missing information is not low risk; distinguish incomplete, stale and unevaluated. Calibrate observed episode duration by stage/segment and capacity; percentile is not approved SLA. Review false positives, alert fatigue and incremental impact. Prioritize feasible within-horizon win potential, value and action, not score alone.

Native forecast = seller/manager categories and pipeline; analytical model = horizon-specific probability, not eventual win probability. Preserve native fields. Historical calibration by stage and due/other; expanding-window backtest; version and window. Future-deal contribution stays outside real deal records, with no double counting. Approve currency/target before production. Recalibrate case probabilities before live use.

## 6. Preventive workflows

| ID | Trigger | Intervention | Exit/control |
|---|---|---|---|
| WF01 Stage Aging | Open and aging above calibrated limit | Review task to owner | Exit/cancel on progression, resolution or closure |
| WF02 Slippage | Close date extended | Record event, request reason, review forecast | Revalidate date/context; deduplicate by event; external history if needed |
| WF03 Negotiation Recovery | High priority, actionable barrier | Manager review and closing plan | Resolved, won, lost or not feasible in period |
| WF04 Next Step | Open, invalid/missing next step | Define action and deadline | Verified next step or closed deal |
| WF05 Lost Deal Intelligence | Closed Lost | Collect reason/context | Complete or documented exception |

Control reenrollment, cooldown, deduplication by deal/rule/event, update/cancel obsolete tasks when possible; logs and failure handling. No automated buyer contact without approval. Use least-privilege external integration if native capability insufficient; no recurring alerts on unreconciled stale/closed deals.

## 7. Enablement and monitoring

Discovery SPICED; Proposal Review impact/criteria; Negotiation decision makers, objections and buying plan; Win/Loss Review causes/evidence. Managers review valuable negotiations and viable proposals, never force dates. Weekly pipeline, aging, slippage, forecast, gap, margin and capacity review. CRO/Finance approve limits and priority. Four-week PRT schedule is an estimate, not a commitment.

Three dashboard levels: CRO bookings/approved target/forecast/gap/scenario; manager cohorts/aging/slippage/conversion/queues; seller tasks/missing evidence/risk/next step. Analytical BI complements CRM historical series and scenarios. See [dashboard brief](../business-analysis/dashboard-brief.md).

## 8. Validation, rollout and rollback

Inventory pipeline, properties, workflows, integrations, permissions and subscription; backup configuration and sample records. Test in sandbox or controlled group: contracts, nulls, duplicates, idempotency, retries, stage rules in UI/API/import, reenrollment, win/loss, score updates and value reconciliation. Define comparison population before pilot; measure quarterly conversion, value won, activities, capacity, future pipeline, discounts/margin, controlling mix and sample. Simple before/after does not establish causality. CRO/Finance/Sales/RevOps approve. Rollback: disable new automations, stop write-back, restore authorized configuration/data preserving history, verify tasks and records. Do not deploy before acceptance. Reassess constraint and gap; H2 may be refuted.

## 9. Economic decision

Q2 scenario gap 208,140. +15 pp on 27 recent deals implies about 235,538 incremental value at fixed assumptions, not guaranteed return. Review nine due negotiations first. Maintain baseline acquisition; incremental decision requires CAC, margin, capacity and payback. No confirmed costs or license; no ROI estimate.

References: [LTP](README.md), [trees](trees.json), notebooks 04–07. Revenue Architecture/SPICED and RFI adapted to this case. Confirm HubSpot capabilities in official documentation and portal before implementation.
