# Retail Insights

End-to-end business analysis project on 8,000 retail transactions across two years, 10 regions, and 3 sales channels.

Combines SQL analysis (DuckDB), an interactive BI dashboard (Streamlit + Plotly), and a structured business analysis report — the complete workflow from raw data to stakeholder-ready findings.

![alt text](image.png)


---

## What this project covers

- **SQL analysis** — revenue, customer segmentation, profitability, month-over-month growth
- **BI dashboard** — interactive filtering by year, region, and channel
- **Business analysis report** — findings, interpretations, and prioritized recommendations written for a non-technical audience
- **Customer segmentation** — RFM-inspired classification (Champion, Loyal, Regular, One-time)
- **Profitability audit** — identifies high-volume, low-margin products that require management attention

---

## Setup

```bash
pip install -r requirements.txt
streamlit run dashboard/main.py
```

---

## Dataset

8,000 transactions generated to reflect realistic retail patterns in a multi-region African market context.

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| order_date | Transaction date (2023-2024) |
| customer_id | Customer identifier |
| product | Product name |
| category | Electronics, Clothing, Food & Beverage, Home & Garden, Sports, Health & Beauty |
| region | 10 regions |
| channel | In-store, Online, Reseller |
| unit_price | Price per unit (FCFA) |
| quantity | Units purchased |
| revenue | Total revenue (unit_price x quantity) |
| cost | Cost of goods |
| profit | Revenue minus cost |

Seasonality is embedded: higher transaction volumes in August-September and November-December.

---

## SQL Analysis

Three analysis files in `sql/`:

| File | Covers |
|---|---|
| `01_revenue_analysis.sql` | Monthly trends, category/region/channel breakdown, top products |
| `02_customer_analysis.sql` | RFM segmentation, acquisition trend, repeat purchase rate |
| `03_profitability_analysis.sql` | Margin ranking, low-margin product identification, MoM growth |

All queries run against DuckDB — no database server required.

```bash
python3 -c "
import duckdb
conn = duckdb.connect()
conn.execute(\"CREATE TABLE sales AS SELECT * FROM read_csv_auto('data/retail_sales.csv')\")
result = conn.execute(open('sql/01_revenue_analysis.sql').read().split(';')[0]).df()
print(result)
"
```

---

## Business Analysis Report

`analysis/business_analysis.md` contains the full analyst report:
- Executive summary
- Revenue performance findings
- Customer retention analysis
- Profitability structure assessment
- 5 prioritized recommendations with expected impact

Written in the format a Business Analyst would deliver to a commercial director or CFO.

---

## Project structure

```
retail-insights/
├── data/
│   └── retail_sales.csv           (8,000 transactions)
├── sql/
│   ├── 01_revenue_analysis.sql
│   ├── 02_customer_analysis.sql
│   └── 03_profitability_analysis.sql
├── dashboard/
│   └── main.py                    (Streamlit BI dashboard)
├── analysis/
│   └── business_analysis.md       (BA report)
├── requirements.txt
└── README.md
```

---

*Author: Vanella Dzikang*
