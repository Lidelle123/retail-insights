"""
Retail Insights — Business Intelligence Dashboard.
Powered by DuckDB (SQL engine) + Plotly + Streamlit.
"""

import os
import duckdb
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

DATA_PATH = os.path.join(os.path.dirname(__file__), "../data/retail_sales.csv")

st.set_page_config(page_title="Retail Insights", layout="wide")


@st.cache_resource
def get_conn():
    conn = duckdb.connect()
    conn.execute(f"""
        CREATE TABLE sales AS
        SELECT * FROM read_csv_auto('{DATA_PATH}')
    """)
    return conn


@st.cache_data
def query(sql: str) -> pd.DataFrame:
    conn = get_conn()
    return conn.execute(sql).df()


# ------------------------------------------------------------------
# Sidebar filters
# ------------------------------------------------------------------

with st.sidebar:
    st.title("Retail Insights")
    st.caption("Business intelligence dashboard")
    st.divider()

    all_years = query("SELECT DISTINCT strftime(order_date, '%Y') AS yr FROM sales ORDER BY yr")["yr"].tolist()
    selected_years = st.multiselect("Year", all_years, default=all_years)

    all_regions = query("SELECT DISTINCT region FROM sales ORDER BY region")["region"].tolist()
    selected_regions = st.multiselect("Region", all_regions, default=all_regions)

    all_channels = query("SELECT DISTINCT channel FROM sales ORDER BY channel")["channel"].tolist()
    selected_channels = st.multiselect("Channel", all_channels, default=all_channels)

    st.divider()
    st.caption("Data: 8,000 retail transactions | 2023-2024")


def where_clause() -> str:
    years_str = ", ".join(f"'{y}'" for y in selected_years) if selected_years else "''"
    regions_str = ", ".join(f"'{r}'" for r in selected_regions) if selected_regions else "''"
    channels_str = ", ".join(f"'{c}'" for c in selected_channels) if selected_channels else "''"
    return f"""
        WHERE strftime(order_date, '%Y') IN ({years_str})
        AND region IN ({regions_str})
        AND channel IN ({channels_str})
    """


W = where_clause()

# ------------------------------------------------------------------
# Main
# ------------------------------------------------------------------

st.header("Retail Insights")

tab_exec, tab_revenue, tab_customers, tab_profitability, tab_sql = st.tabs([
    "Executive Summary", "Revenue", "Customers", "Profitability", "SQL Explorer"
])

# ------------------------------------------------------------------
# Tab 1 — Executive Summary
# ------------------------------------------------------------------

with tab_exec:
    kpis = query(f"""
        SELECT
            COUNT(*)                                              AS orders,
            SUM(revenue)                                          AS total_revenue,
            SUM(profit)                                           AS total_profit,
            ROUND(SUM(profit) * 100.0 / SUM(revenue), 2)         AS margin_pct,
            ROUND(AVG(revenue), 0)                                AS avg_order_value,
            COUNT(DISTINCT customer_id)                           AS unique_customers
        FROM sales {W}
    """).iloc[0]

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("Total Revenue", f"{kpis['total_revenue']:,.0f}")
    c2.metric("Total Profit", f"{kpis['total_profit']:,.0f}")
    c3.metric("Margin", f"{kpis['margin_pct']}%")
    c4.metric("Orders", f"{int(kpis['orders']):,}")
    c5.metric("Avg Order Value", f"{kpis['avg_order_value']:,.0f}")
    c6.metric("Customers", f"{int(kpis['unique_customers']):,}")

    st.divider()

    col_l, col_r = st.columns(2)

    with col_l:
        monthly = query(f"""
            SELECT strftime(order_date, '%Y-%m') AS month,
                   SUM(revenue) AS revenue,
                   SUM(profit) AS profit
            FROM sales {W}
            GROUP BY month ORDER BY month
        """)
        fig = go.Figure()
        fig.add_bar(x=monthly["month"], y=monthly["revenue"], name="Revenue", marker_color="#1B4F72")
        fig.add_scatter(x=monthly["month"], y=monthly["profit"], name="Profit",
                        line=dict(color="#27AE60", width=2))
        fig.update_layout(title="Monthly Revenue vs Profit", barmode="overlay",
                          xaxis_title="Month", yaxis_title="FCFA")
        st.plotly_chart(fig, use_container_width=True)

    with col_r:
        by_cat = query(f"""
            SELECT category, SUM(revenue) AS revenue
            FROM sales {W}
            GROUP BY category ORDER BY revenue DESC
        """)
        fig = px.pie(by_cat, values="revenue", names="category",
                     title="Revenue Share by Category",
                     color_discrete_sequence=px.colors.sequential.Blues_r)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------------------------------
# Tab 2 — Revenue
# ------------------------------------------------------------------

with tab_revenue:
    by_region = query(f"""
        SELECT region, SUM(revenue) AS revenue, SUM(profit) AS profit,
               ROUND(AVG(revenue), 0) AS avg_order_value
        FROM sales {W}
        GROUP BY region ORDER BY revenue DESC
    """)

    fig = px.bar(by_region, x="region", y="revenue",
                 title="Revenue by Region",
                 color="revenue", color_continuous_scale="Blues",
                 text_auto=True)
    fig.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

    col_l, col_r = st.columns(2)

    with col_l:
        by_channel = query(f"""
            SELECT channel, SUM(revenue) AS revenue,
                   ROUND(SUM(profit)*100.0/SUM(revenue), 2) AS margin_pct
            FROM sales {W} GROUP BY channel ORDER BY revenue DESC
        """)
        fig = px.bar(by_channel, x="channel", y="revenue",
                     title="Revenue by Channel",
                     color="margin_pct", color_continuous_scale="Greens",
                     text_auto=True)
        fig.update_layout(coloraxis_colorbar_title="Margin %")
        st.plotly_chart(fig, use_container_width=True)

    with col_r:
        top_products = query(f"""
            SELECT product, SUM(revenue) AS revenue
            FROM sales {W}
            GROUP BY product ORDER BY revenue DESC LIMIT 10
        """)
        fig = px.bar(top_products.sort_values("revenue"), x="revenue", y="product",
                     orientation="h", title="Top 10 Products by Revenue",
                     color="revenue", color_continuous_scale="Blues")
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------------------------------
# Tab 3 — Customers
# ------------------------------------------------------------------

with tab_customers:
    segments = query(f"""
        WITH cs AS (
            SELECT customer_id,
                   COUNT(*) AS order_count,
                   SUM(revenue) AS total_revenue
            FROM sales {W}
            GROUP BY customer_id
        )
        SELECT
            CASE
                WHEN total_revenue >= 500000 AND order_count >= 10 THEN 'Champion'
                WHEN total_revenue >= 200000 AND order_count >= 5  THEN 'Loyal'
                WHEN order_count >= 3                              THEN 'Regular'
                WHEN order_count = 1                               THEN 'One-time'
                ELSE 'At risk'
            END AS segment,
            COUNT(*) AS customers,
            SUM(total_revenue) AS revenue
        FROM cs
        GROUP BY segment ORDER BY revenue DESC
    """)

    col_l, col_r = st.columns(2)
    with col_l:
        fig = px.pie(segments, values="customers", names="segment",
                     title="Customer Segments",
                     color_discrete_sequence=px.colors.qualitative.Set2)
        st.plotly_chart(fig, use_container_width=True)
    with col_r:
        fig = px.bar(segments, x="segment", y="revenue",
                     title="Revenue by Customer Segment",
                     color="segment",
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    repeat = query(f"""
        WITH oc AS (SELECT customer_id, COUNT(*) AS orders FROM sales {W} GROUP BY customer_id)
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
            ROUND(SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END)*100.0/COUNT(*), 1) AS repeat_rate
        FROM oc
    """).iloc[0]

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Customers", f"{int(repeat['total']):,}")
    c2.metric("Repeat Customers", f"{int(repeat['repeat_customers']):,}")
    c3.metric("Repeat Purchase Rate", f"{repeat['repeat_rate']}%")

# ------------------------------------------------------------------
# Tab 4 — Profitability
# ------------------------------------------------------------------

with tab_profitability:
    margins = query(f"""
        SELECT category,
               SUM(revenue) AS revenue,
               SUM(profit) AS profit,
               ROUND(SUM(profit)*100.0/SUM(revenue), 2) AS margin_pct
        FROM sales {W}
        GROUP BY category ORDER BY margin_pct DESC
    """)

    fig = px.bar(margins, x="category", y="margin_pct",
                 title="Profit Margin by Category (%)",
                 color="margin_pct", color_continuous_scale="RdYlGn",
                 text_auto=True)
    fig.add_hline(y=margins["margin_pct"].mean(), line_dash="dash",
                  annotation_text=f"Avg {margins['margin_pct'].mean():.1f}%",
                  line_color="gray")
    fig.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

    mom = query(f"""
        WITH monthly AS (
            SELECT strftime(order_date, '%Y-%m') AS month, SUM(profit) AS profit
            FROM sales {W} GROUP BY month
        )
        SELECT month, profit,
               LAG(profit) OVER (ORDER BY month) AS prev,
               ROUND((profit - LAG(profit) OVER (ORDER BY month))*100.0
                     / NULLIF(LAG(profit) OVER (ORDER BY month), 0), 2) AS mom_pct
        FROM monthly ORDER BY month
    """)

    fig = go.Figure()
    fig.add_bar(x=mom["month"], y=mom["profit"], name="Profit", marker_color="#1B4F72")
    fig.add_scatter(x=mom["month"], y=mom["mom_pct"], name="MoM Growth %",
                    yaxis="y2", line=dict(color="#E74C3C", width=2))
    fig.update_layout(
        title="Monthly Profit + Month-over-Month Growth",
        yaxis=dict(title="Profit (FCFA)"),
        yaxis2=dict(title="MoM %", overlaying="y", side="right"),
    )
    st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------------------------------
# Tab 5 — SQL Explorer
# ------------------------------------------------------------------

with tab_sql:
    st.caption("Run any SQL query against the sales table. Schema: order_id, order_date, customer_id, product, category, region, channel, unit_price, quantity, revenue, cost, profit")

    default_query = """SELECT category,
       COUNT(*) AS orders,
       SUM(revenue) AS total_revenue,
       ROUND(SUM(profit)*100.0/SUM(revenue), 2) AS margin_pct
FROM sales
GROUP BY category
ORDER BY total_revenue DESC"""

    sql_input = st.text_area("SQL query", value=default_query, height=150)

    if st.button("Run", type="primary"):
        try:
            conn = get_conn()
            result = conn.execute(sql_input).df()
            st.dataframe(result, use_container_width=True)
            st.caption(f"{len(result)} rows returned")
        except Exception as e:
            st.error(str(e))
