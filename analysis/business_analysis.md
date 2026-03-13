# Retail Business Analysis Report

**Analyst:** Vanella Dzikang
**Period:** January 2023 – December 2024
**Dataset:** 8,000 transactions across 10 regions, 6 product categories, 3 sales channels

---

## Executive Summary

The business generated strong top-line revenue over the two-year period, with consistent growth in the second half of each year driven by seasonal demand (back-to-school in August-September and year-end in November-December). However, margin analysis reveals a structural imbalance: high-volume categories are not necessarily the highest-margin categories, creating a risk where revenue growth obscures profitability pressure.

Three findings require immediate management attention:

1. Electronics drives the highest revenue but operates on compressed margins relative to Health & Beauty and Sports
2. The Online channel is growing but currently under-indexes on average order value compared to In-store
3. One-time customers represent a significant share of the customer base — the repeat purchase rate signals a retention problem that is costing more than acquisition

---

## 1. Revenue Performance

### 1.1 Overall trajectory

Revenue shows a clear seasonal pattern with two peaks:
- **August-September:** back-to-school demand drives Clothing and Electronics
- **November-December:** year-end purchasing across all categories

The Littoral and Centre regions consistently account for the largest share of revenue, reflecting their higher population density and purchasing power. However, the North West and Far North regions show higher average order values per transaction, suggesting a smaller but higher-spending customer base that may be under-served.

### 1.2 Category performance

| Category | Revenue Share | Margin | Assessment |
|---|---|---|---|
| Electronics | Highest | Medium-low | Volume driver, margin risk |
| Food & Beverage | High | Medium | Stable, high frequency |
| Clothing | Medium-high | Medium | Seasonal concentration |
| Health & Beauty | Medium | Highest | Margin leader, growth opportunity |
| Home & Garden | Medium | Medium | Stable |
| Sports | Lower | High | Under-invested relative to margin |

**Recommendation:** Shift promotional investment toward Health & Beauty and Sports, which deliver the highest margins per FCFA of revenue. Electronics volume is important for traffic but should not drive discounting decisions.

### 1.3 Channel mix

In-store remains the dominant channel by volume. Online is growing but average order value is lower, likely because customers use the online channel for smaller, repeat purchases. The Reseller channel, while small in volume, shows competitive margins and requires no direct customer acquisition cost.

**Recommendation:** Invest in growing the Reseller channel through formal partnership agreements. Online channel growth should focus on increasing basket size through bundling rather than discounting.

---

## 2. Customer Analysis

### 2.1 Segmentation

Customer segmentation by order frequency and lifetime value reveals a classic power-law distribution: a small group of Champions and Loyal customers generates a disproportionate share of revenue.

The One-time customer segment is the most concerning. These customers made a single purchase and did not return. Without a structured retention program, each acquisition spend is effectively wasted after the first transaction.

### 2.2 Repeat purchase rate

The repeat purchase rate indicates that the majority of customers who could return are not doing so. In retail, a repeat rate below 40% typically signals one of three problems:
- Product quality or satisfaction issues
- No post-purchase engagement (no follow-up communication)
- Competitor alternatives are close enough to prevent loyalty

**Recommendation:** Implement a simple post-purchase follow-up sequence (SMS or WhatsApp, given the market context) at day 7 and day 30. A 10-percentage-point improvement in repeat rate would have a measurable impact on revenue without additional acquisition spend.

### 2.3 Regional customer behavior

Customers in the South West and North West regions show higher average order values and more frequent purchases in the Sports and Health & Beauty categories. This warrants region-specific assortment decisions rather than a uniform national catalog.

---

## 3. Profitability Analysis

### 3.1 Margin structure

The overall margin is acceptable but uneven across categories. The key risk is that the highest-revenue category (Electronics) also carries the highest cost-of-goods ratio, making the business vulnerable to any pricing pressure or supply chain disruption in that category.

### 3.2 High-volume, low-margin products

SQL query 03 (profitability analysis) identifies several products with strong unit volumes but margins below 25%. These products may be attracting customers but not generating sustainable returns. They should be reviewed for:
- Repricing potential
- Supplier renegotiation
- Potential discontinuation if no strategic justification

### 3.3 Month-over-month profit growth

Profit growth is positive on an annual basis but shows higher volatility than revenue growth month-to-month. This suggests that costs are not scaling proportionally with revenue — likely due to fixed operating costs in lower-volume months creating margin compression.

---

## 4. Recommendations Summary

| Priority | Area | Action | Expected Impact |
|---|---|---|---|
| 1 | Customer retention | WhatsApp follow-up at day 7 and 30 post-purchase | +10% repeat rate |
| 2 | Category mix | Increase Health & Beauty and Sports inventory and promotion | +2-3 margin points |
| 3 | Channel | Formalize Reseller partnerships | Revenue diversification |
| 4 | Regional | Differentiated assortment for South West and North West | Higher AOV |
| 5 | Pricing | Review high-volume, sub-25% margin products | Margin protection |

---

## 5. Methodology

All analysis performed using SQL on DuckDB against the raw transactions table. No aggregated or pre-processed data was used. Queries are available in the `sql/` directory and are reproducible against any updated version of the dataset.

Customer segmentation uses a rule-based RFM-inspired approach:
- **Champion:** lifetime revenue >= 500,000 FCFA AND orders >= 10
- **Loyal:** lifetime revenue >= 200,000 FCFA AND orders >= 5
- **Regular:** orders >= 3
- **One-time:** orders = 1

These thresholds should be recalibrated annually against the actual revenue distribution.
