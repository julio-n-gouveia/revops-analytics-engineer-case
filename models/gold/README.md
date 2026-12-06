# Gold layer: dimensional model

The Gold model is reproducible from Bronze/Silver DuckDB views registered in notebook 02.

| Object | Type | One row represents | Key |
|---|---|---|---|
| dim_date | Dimension | Calendar day | date_key |
| dim_quarter | Dimension | Quarter in target source | quarter_key |
| dim_owner | Dimension | Owner in available source | owner_id |
| dim_deal | Dimension | Deal and descriptive attributes | deal_id |
| fact_deals | Fact | Deal in received metadata | deal_id |
| fact_pipeline_snapshot | Periodic fact | Deal on an observation date | deal_id + snapshot_date_key |
| fact_targets | Fact | Owner target per quarter | quarter_key + owner_id |

## Decisions

1. dim_deal stores record type, deal type, order type, industry, region, size and source.
2. Stage and forecast category remain categorical attributes in facts; source lacks reference attributes justifying separate dimensions.
3. dim_quarter matches the target grain, avoiding arbitrary date assignment.
4. dim_owner has one row per owner and available start/end dates. No invented SCD2 or historical assignments.
5. fact_deals and fact_pipeline_snapshot differ in grain; aggregate before joining measures.
6. deal_amount_reported is not automatically bookings; reported close date is not necessarily actual closing date.
7. Snapshot value is semi-additive: sum across deals on the same date, never across dates.
8. fact_targets preserves eligible_official_target. The current script sets all rows to zero as a conservative fail-closed guard, not proof every target is invalid. role_coverage is separate; it does not approve targets. Validate currency, attribution and eligibility before official attainment.
9. Owner emails are excluded from Gold because not required.

## Relationships

dim_deal 1:N fact_pipeline_snapshot, 1:1 fact_deals at current grain. dim_owner 1:N each fact. dim_date 1:N fact_deals and fact_pipeline_snapshot in distinct date roles. dim_quarter 1:N fact_targets.

## Limits and execution

Snapshots are weekly observed states, not exact transition timestamps. Owner source lacks complete historical assignment/segment changes. targets_scenario_unvalidated is not an official target. Confirm commercial semantics before official KPIs. Notebook 03 executes SQL, validates grain, keys, references, reconciliation and fan-out risk. SQL is idempotent and leaves Bronze/Silver intact.

Eligibility note: 94 full role-coverage quarters, 4 partial, 4 after role end, 2 before role start. All 104 eligibility flags false by default pending business approval, not 104 rejected targets.
