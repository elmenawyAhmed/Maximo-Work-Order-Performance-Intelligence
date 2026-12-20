# Maximo Work Order Performance & Intelligence

**Maintenance analytics · IBM Maximo · Eclipse BIRT · DB2 · JavaScript**

Where do work orders spend time, and which ones deserve a supervisor's attention? This portfolio case study follows a work order from approval through execution and closure.

> All results are illustrative. The demonstration data is unsuitable for evaluating teams, sites or financial performance.

## Report preview

All three pages use **demo data**. Select a page to open the full-resolution PNG.

[![Executive summary, management review and stage durations](screenshots/report-1.png)](screenshots/report-1.png)

<details>
<summary>Page 2 · Work order lifecycle and status history</summary>

[![Lifecycle and workflow details](screenshots/report-2.png)](screenshots/report-2.png)

</details>

<details>
<summary>Page 3 · Transitions, repeat repairs and follow-up actions</summary>

[![Transition counts, rework analysis and suggested actions](screenshots/report-3.png)](screenshots/report-3.png)

</details>

## Explore the report

- [Case study and 90-day pilot](docs/Case-Study.md) — interpret 69 demonstration orders and four review flags.
- [KPI definitions](docs/KPIs.md) — understand stage durations, repeated holds and the 30-day repair window.
- [Runnable example](demo.py) — inspect the calculations on a separate, small synthetic dataset.

```mermaid
flowchart LR
    A[Order history] --> B[Time by stage]
    A --> C[Status changes and holds]
    D[Asset repair history] --> E[Repeat repair candidates]
    B --> F[Management review]
    C --> F
    E --> F
```

## Run locally

Download the repository and run the following command from its root with Python 3.8 or later. No packages, credentials or database connection are required.

```bash
python demo.py
```

Order B should show four changes and repeated holds. Approval accounts for 18 of 32 hours. The separate repair example checks the 30-day boundary and an empty denominator.

## Scope

The original report uses Maximo work orders and status history. This public edition contains an independent educational example and documentation. It excludes the deployment template, branded exports, production data and database configuration.
