# Project architecture and conventions

## Principle and flow

Separate responsibilities without adding abstractions the case does not require.

```text
Workbook -> Bronze -> Silver -> DuckDB / Gold
                                      |
                                      v
                            Business Analytics
                                      |
                                      v
                            Executive dashboard
```

| Directory | Responsibility | Rule |
|---|---|---|
| data/bronze | Structural source copies | No manual edits |
| data/silver | Processed data and flags | Traceable rules |
| data/warehouse | Local DuckDB database | Generated, not committed |
| models/gold | Dimensional SQL | Preserve grain and keys |
| src/revops_analytics | Reusable logic | Small testable functions |
| notebooks | Narrative and execution | Do not duplicate reusable logic |
| scripts | Repeatable transformations | Deterministic execution |
| tests | Contracts and reconciliations | Fail when assumptions change |
| docs | Architecture and results | Separate facts, hypotheses and limitations |

Bronze preserves the received representation; Silver applies justified transformations and records flags; Gold organizes dimensions and facts. Consume the layer appropriate to the analytical question. Functions live in src, notebooks call them and explain evidence, tests verify contracts. Weekly snapshots support interval estimates, not exact timestamps. Do not sum pipeline value across dates. Open episodes are censored, not losses.

## Notebook sequence

01 profiling/quality; 02 DuckDB Bronze/Silver; 03 Gold dimensions and facts; 04 Q1 forecast bridge; 05 funnel conversion and aging; 06 Q2 forecast and action plan; 07 LTP and operating architecture.

## Business analysis convention

Define the decision, operational metric and limitations; identify population; reconcile results; locate loss, delay and predictability signals; investigate funnel and drivers; use LTP where evidence supports causal hypotheses; translate findings into actions and dashboard. Introduce only concepts needed for the next test. Avoid premature layers, classes and services: pure functions, notebooks, scripts and contract tests are sufficient here.
