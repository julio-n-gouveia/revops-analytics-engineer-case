# Logical Thinking Process: Innovatech

**Status:** logical design and proposed intervention, not causal validation or deployment. Evidence: BA01 (Q1 forecast bridge), BA02 (funnel/aging), BA03 (Q2 forecast and scenarios). Prospective cutoff March 31, 2025; Q2 April 1–June 30, 2025. Scope: opportunity acquisition through bookings, not the whole company. CRO is the proposed sponsor.

This is the reasoning log, not a substitute for the calculation code. Diagrams originate from [trees.json](trees.json) and are rendered in [notebook 07](../../notebooks/07_ltp_revenue_architecture.ipynb). Color indicates status, not statistical significance: red = observed/reported undesirable effect or risk; amber = hypothesis/scenario; blue = condition/injection; green = goal/desired effect/guardrail. CRT/FRT edges are candidate causal mechanisms.

## Analytical reasoning before LTP

1. **Quality before KPIs.** Preserve Bronze, normalize dates in Silver, reconcile Gold facts and dimensions. 700 deals, 650 with history, 8,321 weekly snapshots and 104 target rows blocked for official use. The 50 deals without snapshots were created in August 2025, beyond snapshot coverage and outside Q2. Raw target growth is consistent with 1.15 applied 13 times per quarter; intended formula not confirmed.
2. **Q1 diagnosis.** Do not force the data to reproduce the reported 18%. Bookings proxy: 22 wins and 949,347 using reported close date. Initial December 30 cohort: 85 deals, 4,857,615, 66 early stage (77.6% of count, 70.9% of value). Eight cohort wins (286,309); 14 outside (663,038, 69.8% of value). Historical Q2–Q4 2024 benchmark: approximately 10.7 expected wins versus eight. Proposal 1/10 versus 7/23; Negotiation 4/9 versus 7/13. Four Best Case Negotiation losses worth 646,220 at cutoff; do not add to conversion deficit because effects overlap. Seven open deals had close dates slip beyond Q1. Implied target if reported −18% is valid: about 1,157,740; gap 208,393. Notebook 04 counterfactuals are not guaranteed recovery.
3. **Q2 forecast.** Only state and outcomes observable by March 31 are used. Hypothetical target compounds 15% per owner per quarter from Q1 2024, five increments. 76 due recent deals worth 4,251,979, 3.18x gross coverage, 77.9% of value early stage. Another 54 recent existing deals have other dates. Last-known status is not a simultaneous pipeline; seven-day freshness is exploratory. Historical stage/cohort rates estimate observed gains in the quarter and historical new-deal contribution, without fictional deals. Base forecast 1,127,401 (508,533 due + 358,349 other + 260,518 new); scenario target 1,335,541; attainment 84.4%; gap 208,140. Components may not add exactly due to rounding. Not a current forecast for 2026.
4. **Q2 decision.** Review 27 recent Proposal/Negotiation opportunities (16/11; total 1,570,256), starting with nine due negotiations. Pull forward other deals only when buyer timing permits. A +15 percentage-point sensitivity in within-quarter win probability adds 235,538 at fixed values; about +13.3 points covers the base gap. Acquisition-only sensitivity requires about 96 incremental opportunities at unchanged historical productivity. Without costs, margin and capacity, no ROI comparison is possible.
5. **Why H2.** Investigate system conditions (progression and risk governance) rather than blaming individual sellers (H1). TOC emphasizes global performance; it does not establish H2. Seller execution, offer, price, competition, demand, timing and capacity remain competing explanations. Negotiation is an economic priority, not a proven systemic constraint.

**Metric boundaries.** 46.5% (87 wins / 187 resolved Negotiation exits) describes all observed history through June 9, not quarterly closing probability. 100/104 observed losses occurred there. Prospecting estimated median completed episode duration: 21–34 days. On June 9, 365/445 last open states were >30 days old. This later evidence is diagnostic, never a Q2 forecast feature. BA03 uses first observed win plus reported close date within the quarter, unlike BA01's retrospective proxy. Currency is unknown. Two already observed Closed Won deals at March 31 have Q2 reported close dates (143,297); recognizing this amount in Q2 would reduce the gap to 64,843 in a simple additive sensitivity, not a recalibrated forecast.

## Logical trees

### 01 · IO Map — desired state

Necessity logic: to achieve the upper node, the lower requirements must be met. Scope: acquisition through bookings, not corporate profit.

```mermaid
flowchart BT
    G["G01 | Growing, predictable and sustainable bookings"]
    F1["FCS01 | Sufficient pipeline"]
    F2["FCS02 | Efficient conversion"]
    F3["FCS03 | Reliable forecast"]
    F4["FCS04 | Operational control"]
    N1["Suitable volume, fit, value and maturity"]
    N2["Timely progression, barriers addressed, viable closing"]
    N3["Validated targets, realistic dates, calibrated probabilities"]
    N4["Timely data, capacity and timely decisions"]
    N1 --> F1
    N2 --> F2
    N3 --> F3
    N4 --> F4
    F1 --> G
    F2 --> G
    F3 --> G
    F4 --> G
    style G fill:#DCFCE7,stroke:#15803D,color:#172033
    style F1 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style F2 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style F3 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style F4 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style N1 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style N2 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style N3 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style N4 fill:#EFF6FF,stroke:#2563EB,color:#172033
```

**Desired state.** The four critical success factors are proposals to validate with the CRO. The quarterly target is an indicator of the goal, not a definition of profit. Retention, margin and delivery are not measured; economic sustainability is a guardrail.

### 02 · CRT — current reality

Dashed lines indicate hypotheses, not demonstrated causality. UDE05/06 are related signals, not proven causes of loss. The reported gap depends on a valid target.

```mermaid
flowchart BT
    U1["UDE01 | Q1: −18% reported by the CRO"]
    Q2["Q2 projected risk: −15.6% in scenario"]
    U2["UDE02 | 66/85 early stage at Q1 start"]
    U3["UDE03 | Proposal: 1/10 vs 7/23 historical wins"]
    U4["UDE04 | 4 Best Case Negotiation losses: 646,220 at cutoff"]
    H3["H03 | Maturity and timing insufficiently validated"]
    H4["H04 | Buying barriers not resolved in time"]
    H5["H05 | Risks identified too late"]
    H2["H02 | System does not ensure progression based on buying evidence (candidate critical cause)"]
    U5["UDE05 | 69.8% of Q1 value outside initial cohort"]
    U6["UDE06 | 365/445 last open states &gt;30 days old on Jun 9"]
    U2 -.-> U1
    U3 -.-> U1
    U4 -.-> U1
    H3 -.-> U2
    H4 -.-> U3
    H4 -.-> U4
    H5 -.-> H4
    H2 -.-> H3
    H2 -.-> H4
    H2 -.-> H5
    U5 -.->|investigate| H2
    U6 -.->|investigate| H2
    U2 -.->|recurring risk| Q2
    style U1 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style Q2 fill:#FEF3C7,stroke:#B45309,color:#172033
    style U2 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style U3 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style U4 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style H3 fill:#FEF3C7,stroke:#B45309,color:#172033
    style H4 fill:#FEF3C7,stroke:#B45309,color:#172033
    style H5 fill:#FEF3C7,stroke:#B45309,color:#172033
    style H2 fill:#FEF3C7,stroke:#B45309,color:#172033
    style U5 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style U6 fill:#FEE2E2,stroke:#B91C1C,color:#172033
```

**Effects and tests.** UDE01 is reported; UDE02–06 are observations with documented denominators. Candidate H2: the system does not ensure opportunity progression and closing forecasts based on verifiable buyer evidence. H03–05 are hypothetical mechanisms; low observability may be an extract limitation rather than a CRM defect. Projected Q2 is not an observed UDE. Do not sum losses, maturity and misses to infer causal contribution.

### 03 · EC — candidate conflict

Necessity logic. D and D' are incompatible only if they compete for the same scarce resource. This policy has not been confirmed at the client.

```mermaid
flowchart BT
    A["A | Achieve bookings sustainably"]
    B["B | Sufficient opportunity volume"]
    C["C | Make effective use of existing capacity and resources"]
    D["D | Incremental resources for acquisition"]
    DP["D' | Incremental resources for conversion"]
    I["INJ01 | Maintain baseline acquisition; prioritize recovery and decide expansion based on residual gap"]
    B --> A
    C --> A
    D -.-> B
    DP -.-> C
    D -.->|conflict to validate| DP
    I -->|challenges assumption| D
    I --> DP
    style A fill:#DCFCE7,stroke:#15803D,color:#172033
    style B fill:#EFF6FF,stroke:#2563EB,color:#172033
    style C fill:#EFF6FF,stroke:#2563EB,color:#172033
    style D fill:#FEF3C7,stroke:#B45309,color:#172033
    style DP fill:#FEF3C7,stroke:#B45309,color:#172033
    style I fill:#DBEAFE,stroke:#1D4ED8,color:#172033
```

**Assumptions.** Sufficient volume does not imply more media spending; improving conversion does not require stopping acquisition. The resource conflict is real only if budget or capacity is shared and scarce. Preserve baseline generation and use the residual gap to decide incremental investment; test cost, capacity and payback.

### 04 · FRT — future reality

Prospective, conditional connections. More reliable forecasting supports decisions; it does not directly generate bookings. AND means joint conditions, not a guarantee.

```mermaid
flowchart BT
    DE1["DE01 | Bookings meet validated target"]
    DE5["DE05/06 | More reliable forecast and commercial status"]
    V["Sufficient incremental value without sacrificing margin"]
    F["Risk and gap detected in time"]
    DE2["DE02/03 | Verifiable maturity and efficient progression"]
    DE4["DE04 | Fewer avoidable losses"]
    OBS["Observable buyer and opportunity status"]
    I1["INJ01 | Priority by closing potential"]
    I2["INJ02 | Progression based on buying evidence"]
    I3["INJ03 | Barriers identified and addressed"]
    I4["INJ04 | Forecast calibrated and monitored"]
    C["Joint conditions: demand, offer, capacity, adoption, viable timing; acquisition and margin preserved"]
    V -.-> DE1
    F -.-> DE5
    DE2 -.-> V
    DE4 -.-> V
    OBS -.-> F
    I1 -.-> DE4
    I2 -.-> DE2
    I3 -.-> DE4
    I3 -.-> OBS
    I4 -.-> F
    C --> I1
    C --> I2
    C --> I3
    C --> I4
    style DE1 fill:#DCFCE7,stroke:#15803D,color:#172033
    style DE5 fill:#DCFCE7,stroke:#15803D,color:#172033
    style V fill:#EFF6FF,stroke:#2563EB,color:#172033
    style F fill:#EFF6FF,stroke:#2563EB,color:#172033
    style DE2 fill:#DCFCE7,stroke:#15803D,color:#172033
    style DE4 fill:#DCFCE7,stroke:#15803D,color:#172033
    style OBS fill:#DCFCE7,stroke:#15803D,color:#172033
    style I1 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style I2 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style I3 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style I4 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style C fill:#EFF6FF,stroke:#2563EB,color:#172033
```

**Injections.** INJ01 prioritize viable potential; INJ02 evidence-based progression; INJ03 address risks and objections; INJ04 calibrate and review forecast. Effective interventions and real buyer demand/decisions are necessary to generate bookings. DE01–06 are desired states, not achieved results. The +15 percentage-point scenario is not an expected causal effect.

### 05 · NBR — negative branches and prevention

Prospective risks; preventive injections are integral to the solution, not optional.

```mermaid
flowchart BT
    R1["NBR01 | Future pipeline weakens"]
    R2["NBR02 | Margin deteriorates"]
    R3["NBR03 | Selling capacity declines"]
    M1["Early stages receive less attention"]
    M2["Excessive discounts"]
    M3["Administrative burden"]
    S1["Priority on closing"]
    S2["Pressure to close the gap"]
    S3["Stricter rules"]
    P1["Preserve acquisition, qualification and nurturing"]
    P2["Margin thresholds and Finance approval"]
    P3["Minimum evidence, automation and capacity monitoring"]
    S1 -.-> M1
    M1 -.-> R1
    S2 -.-> M2
    M2 -.-> R2
    S3 -.-> M3
    M3 -.-> R3
    P1 -.->|prevents| M1
    P2 -.->|prevents| M2
    P3 -.->|prevents| M3
    style R1 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style R2 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style R3 fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style M1 fill:#FEF3C7,stroke:#B45309,color:#172033
    style M2 fill:#FEF3C7,stroke:#B45309,color:#172033
    style M3 fill:#FEF3C7,stroke:#B45309,color:#172033
    style S1 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style S2 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style S3 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style P1 fill:#F0FDF4,stroke:#15803D,color:#172033
    style P2 fill:#F0FDF4,stroke:#15803D,color:#172033
    style P3 fill:#F0FDF4,stroke:#15803D,color:#172033
```

**Preventive trims.** Maintain baseline acquisition and nurturing; approve discount and margin thresholds and track concessions; require minimum evidence and automate collection without consuming selling time. Monitor future pipeline, margin and capacity with bookings. Review or pause if they deteriorate.

### 06 · PRT — strategic implementation

Proposed necessity and precedence dependencies. Target validation, audit and recovery can start in parallel.

```mermaid
flowchart BT
    O["OBJ01 | Commercial governance operating and recovery initiated"]
    IO6["IO06 | Eligible closing plans underway"]
    IO7["IO07 | Process validated in pilot"]
    IO8["IO08 | Forecast validated and weekly review established"]
    IO5["IO05 | Capacity and owners aligned"]
    IO4["IO04 | Progression criteria approved"]
    IO1["IO01 | Targets validated"]
    IO2["IO02 | Pipeline reconciled"]
    IO3["IO03 | Loss reasons and barriers investigated"]
    IO6 --> O
    IO7 --> O
    IO8 --> O
    IO5 --> IO6
    IO5 --> IO7
    IO4 --> IO7
    IO1 --> IO8
    IO2 --> IO6
    IO2 --> IO8
    IO3 --> IO4
    IO2 --> IO4
    style O fill:#DCFCE7,stroke:#15803D,color:#172033
    style IO6 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO7 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO8 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO5 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO4 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO1 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO2 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style IO3 fill:#EFF6FF,stroke:#2563EB,color:#172033
```

**Acceptance and proposed owners.** IO01 CRO/Finance: approve target and bookings definition; IO02 RevOps: reconcile status, owner, value and timing; IO03 Enablement: document reasons and evidence; IO04 RevOps/Sales: approve RFI criteria; IO05 management: agree capacity, roles and priorities; IO06 closers/management: review 27 deals and plan only eligible ones; IO07 RevOps/Sales: pilot without material deterioration in margin/capacity; IO08 RevOps/CRO: validate forecast and weekly review. Start immediate recovery in parallel with process design.

### 07 · Technical PRT — HubSpot

Candidate blueprint. License and real portal not verified; criteria and controls depend on approval.

```mermaid
flowchart BT
    O["Operational HubSpot integrated with analytics layer"]
    T8["IO-T08 | Pilot approved, rollback and guardrails"]
    T5["IO-T05 | Preventive workflows"]
    T7["IO-T07 | Playbooks and adoption"]
    T6["IO-T06 | Forecast and targets reconciled"]
    T4["IO-T04 | Deal Health instrumented"]
    T3["IO-T03 | Evidence-based pipeline governance"]
    T2["IO-T02 | Properties and semantics approved"]
    T1["IO-T01 | Identities and sources reconciled"]
    P["Access, license, sponsor, permissions and security"]
    T8 --> O
    T5 --> T8
    T7 --> T8
    T6 --> T8
    T4 --> T5
    T3 --> T5
    T3 --> T7
    T3 --> T6
    T2 --> T4
    T2 --> T3
    T1 --> T2
    T1 --> T6
    P --> T1
    style O fill:#DCFCE7,stroke:#15803D,color:#172033
    style T8 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T5 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T7 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T6 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T4 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T3 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T2 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style T1 fill:#EFF6FF,stroke:#2563EB,color:#172033
    style P fill:#EFF6FF,stroke:#2563EB,color:#172033
```

**Technical prerequisites.** IO-T01 reconcile keys and sources; IO-T02 property contracts; IO-T03 stage criteria; IO-T04 risk and freshness; IO-T05 automation cancellation and deduplication; IO-T06 forecast and targets; IO-T07 enablement and adoption; IO-T08 pilot and rollback. See [blueprint](hubspot-blueprint.md).

### 08 · Operational and data architecture

Proposed data flow, not causal dependencies. Arrows indicate integration direction. The case warehouse is not a validated production architecture.

```mermaid
flowchart BT
    CRM["HubSpot | Deals, owners, activities, evidence"]
    ETL["API + n8n/Python | Incremental extraction, events, reconciliation"]
    SYNC["Idempotent write-back | Versioned analytical properties"]
    DATA["Bronze → Silver → Gold | DuckDB, SQL, history"]
    MODEL["Python | Risk, horizon-specific probability, expected bookings"]
    BI["Analytical BI | Future generation, scenarios and backtest"]
    OPS["CRM dashboards, tasks, playbooks and native forecast"]
    CRM --> ETL
    ETL --> DATA
    DATA --> MODEL
    MODEL --> SYNC
    SYNC --> CRM
    MODEL --> BI
    CRM --> OPS
    style CRM fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style ETL fill:#EFF6FF,stroke:#2563EB,color:#172033
    style SYNC fill:#EFF6FF,stroke:#2563EB,color:#172033
    style DATA fill:#EFF6FF,stroke:#2563EB,color:#172033
    style MODEL fill:#EFF6FF,stroke:#2563EB,color:#172033
    style BI fill:#DCFCE7,stroke:#15803D,color:#172033
    style OPS fill:#DCFCE7,stroke:#15803D,color:#172033
```

**Separation of responsibilities.** CRM owns operational status and activity. The warehouse owns historical evidence, reproducible calculations and scenarios. Bidirectional integration only for authorized fields. Do not import historical records as active opportunities or confuse native forecast with a fixed-horizon model.

### 09 · EST — executive diagnosis

Condensed CRT. 69.8% indicates composition and predictability, not incremental losses. Q2 is a separate prospective scenario.

```mermaid
flowchart BT
    U["Q1: −18% reported by the CRO"]
    F["Q2: risk of 15.6% below hypothetical target"]
    A["77.6% early stage at Q1 cutoff"]
    B["4 lost negotiations: 646K at cutoff"]
    C["69.8% of bookings value outside initial cohort"]
    H["Potentially insufficient maturity and risk governance (H2)"]
    A -.-> U
    B -.-> U
    H -.-> A
    H -.-> B
    H -.-> C
    A -.-> F
    style U fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style F fill:#FEF3C7,stroke:#B45309,color:#172033
    style A fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style B fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style C fill:#FEE2E2,stroke:#B91C1C,color:#172033
    style H fill:#FEF3C7,stroke:#B45309,color:#172033
```

**Message to CRO.** Q1 miss is consistent with maturity risk, high-value losses and low predictability. H2 merits investigation, not blame. Evidence: notebooks 04 and 05. Q2 is a separate scenario in notebook 06.

### 10 · EST — executive decision

Condensed FRT. Closing the gap is a scenario, not a promise; the forecast supports action. Guardrails preserve systemic performance.

```mermaid
flowchart BT
    D1["Goal: close the 208K gap (Q2 scenario)"]
    D2["More predictable commercial management"]
    A["Higher within-period conversion if interventions work"]
    B["Better visibility of maturity and risks"]
    I1["Prioritize mature deals and address barriers"]
    I2["Evidence-based progression + calibrated forecast"]
    T["HubSpot + data: criteria, score, workflows, playbooks, monitoring"]
    G["Maintain baseline acquisition, protect margin and capacity; test in pilot"]
    A -.-> D1
    B -.-> D2
    I1 -.-> A
    I2 -.-> B
    I2 -.-> A
    T --> I1
    T --> I2
    G --> T
    style D1 fill:#DCFCE7,stroke:#15803D,color:#172033
    style D2 fill:#DCFCE7,stroke:#15803D,color:#172033
    style A fill:#DCFCE7,stroke:#15803D,color:#172033
    style B fill:#DCFCE7,stroke:#15803D,color:#172033
    style I1 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style I2 fill:#DBEAFE,stroke:#1D4ED8,color:#172033
    style T fill:#EFF6FF,stroke:#2563EB,color:#172033
    style G fill:#F0FDF4,stroke:#15803D,color:#172033
```

**Requested decision.** Approve priority review of 27 deals, operational audit and CRM governance pilot, preserving baseline acquisition. Approve incremental expansion only after assessing the residual gap, capacity, marginal cost and timing. The EST condenses CRT/FRT while preserving references and caveats for questions.

## CLR: logic audit and revision criteria

| Link | Priority reservation | Missing evidence / test | Status |
|---|---|---|---|
| H2 → incompatible maturity | Existence, causality, additional cause | Review stage criteria, buyer decisions and close dates; compare late generation and mix | Hypothesis |
| H2 → final-stage losses | Insufficiency, additional cause | Audit won/lost deals by segment, pricing, product, competition, decision-maker access and capacity; seek cases where correct criteria did not prevent loss | Hypothesis |
| Stale snapshots → limited intervention | Cause-effect reversal | Separate CRM failure from extraction gap; verify activity and risk review before loss | Hypothesis |
| Injections → more wins | Predicted effect, insufficiency | Pilot comparable cohorts, horizon-specific wins and guardrails; do not confuse probability updates with sales | Untested |
| More acquisition → recovery | Additional cause, clarity | Measure ticket, conversion, time to close, capacity, CAC and marginal cost | Untested |
| Better forecast → more bookings | Tautology, causality | Forecast guides decisions; measure intervention and actual closure separately | Not a direct link |

Apply all eight Categories of Legitimate Reservation: clarity, entity existence, causality existence, cause insufficiency, additional cause, cause-effect reversal, predicted effect existence and tautology. No root cause has been validated with the client.

## Roadmap and gates

- **Week 1:** validate targets and bookings, reconcile data, review priority negotiations, start loss audit; preserve baseline generation.
- **Week 2:** review proposals, identify barriers and approve RFI criteria, field contracts and capacity.
- **Week 3:** implement and test properties, integrations, alerts and playbooks in an authorized environment; calibrate forecast.
- **Week 4:** evaluate pilot, reconcile metrics, approve or correct and recalculate gap. Assess incremental acquisition only after measuring residual potential and economics. Do not wait four weeks when buyer timing requires earlier review.
- Schedule, owners and platform are proposed; no real portal or confirmed license/capacity. Transition Tree omitted from executive scope: detailed PRT and backlog support planning; irreversible actions require their own tests.

## Sources and artifacts

- H. William Dettmer (2007), *The Logical Thinking Process*, chapters 2–7, appendix B.
- [Business Analysis 01](../business-analysis/q1-forecast-diagnostic.md), [Business Analysis 02](../business-analysis/funnel-conversion-stage-aging.md), [Q2 notebook](../../notebooks/06_q2_forecast_action_plan.ipynb), [technical blueprint](hubspot-blueprint.md), [dashboard brief](../business-analysis/dashboard-brief.md).
