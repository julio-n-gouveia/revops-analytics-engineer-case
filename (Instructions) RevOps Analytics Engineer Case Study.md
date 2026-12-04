## **Lean Layer – RevOps Analytics Engineer Case Study**

### **Disclaimer**

### ***About the case:** This case study intentionally includes ambiguous elements to simulate a real-life scenario. The expectation is for you to perform thorough due diligence with the provided context. Clearly state assumptions made or caveats in your deliverables.*

### *You’ll have the opportunity to share your findings and questions during the live delivery call (panel interview).*

**On AI use:** We use AI and we expect you to. Using it in this case is acceptable but we expect any AI outputs to be thoroughly reviewed by human eyes.

What we evaluate is what you did after the model handed you an answer, including: 

1. whether you checked the numbers it produced   
2. whether your three insights are three mechanisms or one idea written three ways   
3. whether the assumptions behind every number are stated  
4. whether you can reproduce and defend the calculation live, without AI 

AI assistance will not be permitted during the delivery call. We will pick claims from your deliverable and ask how each number was built and why you kept it. 

### **Scenario**

You just joined **Innovatech**, a 50-person SaaS firm.  
 The CRO asks:

1. “We missed Q1 bookings by **18 %**, what blew the forecast?”  
2. “Where are deals stalling, and why?”  
3. “Given today’s pipe, are we on track for next quarter?”

---

### **Your Mission (90-minute cap)**

| Task | Details |
| :---- | :---- |
| Model & clean | the four CSVs provided. |
| Surface | three crisp insights that answer the CRO. |
| Record | a ≤ 5-minute screen-share video (insights\_video.mp4) in which you: • show one visual per insight, and • spend ≤ 90 s on your data-strategy recap (structure, assumptions, next data-quality fix). |
| Deliverables | • Loom recording (≤ 5 min, clear audio, no editing needed) **• Modelling artifact (SQL, dbt project, notebook or repo: show relationships, grain, transformations and its layer and fixes)** • Executive summary (1 page maximum. Answer first: the three insights, what each one means for next quarter, and what you would do about it) |
|  |  |

---

### **Data Package**

[Here's the data package](https://docs.google.com/spreadsheets/d/1U7Sp4WpBmXIXlNpvmSFs2qse_KadA3KB_-jzprbUKjg/edit?gid=0#gid=0), **please make your own copy for you to start working.**

| CSV | Approx. rows | Notes |
| :---- | :---- | :---- |
| owners.csv | 13 | Basic owner metadata |
| deals\_meta.csv | 700 | Deal-level attributes |
| targets.csv | 104 | Quarterly bookings targets |
| deals\_snapshot.csv | ≈ 8 300 | Weekly pipeline snapshots |

**Snapshot columns:** `deal_id · snapshot_date · stage · forecast_category · amount · close_date · owner_id`  
 

**Stages:** Prospecting → Qualification → Proposal → Negotiation → Closed Won / Closed Lost

