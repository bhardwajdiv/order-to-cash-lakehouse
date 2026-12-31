# Order-to-Cash Lakehouse

A data engineering project that takes raw e-commerce events through bronze, silver and gold layers on Databricks, then reconciles orders against payments to find exceptions.

> **Status: in progress.** Phase 0 (setup) is done, Phase 1 is next. Anything not ticked below is planned, not built.

## The problem

An online store records an order in one system and the payment in another. Payments arrive late, arrive twice, or do not match the order amount. This pipeline aims to produce clean order data and a daily list of the orders where the money does not add up.

## Planned architecture

```mermaid
flowchart LR
    A[Public events by day] --> L[Landing volume]
    G[Synthetic orders, payments, refunds] --> L
    L --> B[Bronze: raw, append-only]
    B --> S[Silver: typed, deduplicated]
    B --> Q[Quarantine: rejected rows]
    S --> D[Gold: star schema and KPIs]
    S --> R[Gold: order vs payment exceptions]
```

## Stack

Databricks Free Edition, PySpark, Spark SQL, Delta Lake, Python.

## Data

- **Events:** [eCommerce behavior data from multi category store](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store) by Michael Kechinov / REES46. The data is not stored in this repository; download it from Kaggle.
- **Orders, payments and refunds:** synthetic, created by a generator in this repository (planned).

## Repository layout

| Folder | Contents |
|---|---|
| `src/prepare/` | Splits the monthly source file into daily files |
| `src/generator/` | Synthetic daily orders, payments and refunds (planned) |
| `sql/` | Schema, volume and table definitions |
| `notebooks/` | Databricks notebooks |
| `docs/` | Design notes and diagrams |

## Setup

1. Download the October 2019 file from Kaggle.
2. Split the first 7 days into daily files (standard library only, Python 3.10+):

   ```
   python src/prepare/split_by_day.py path/to/2019-Oct.csv path/to/daily --days 7
   ```

3. Run `sql/00_setup.sql` in Databricks to create the schema and volume.
4. Upload the daily files to the `landing` volume, inside an `events` directory.

## Progress

- [x] Phase 0: setup.
- [ ] Phase 1: explore the data with PySpark and SQL
- [ ] Phase 2: bronze layer
- [ ] Phase 3: synthetic data generator
- [ ] Phase 4: silver layer with MERGE and quarantine
- [ ] Phase 5: data-quality checks
- [ ] Phase 6: gold star schema
- [ ] Phase 7: order and payment reconciliation
- [ ] Phase 8: scheduled workflow
- [ ] Phase 9: dashboard and documentation
