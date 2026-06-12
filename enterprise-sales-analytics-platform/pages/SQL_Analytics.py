import streamlit as st
import sqlite3
import pandas as pd

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(page_title="SQL Analytics", page_icon="🗄️", layout="wide")

st.title("🗄️ SQL Analytics Dashboard")
st.markdown("Business insights generated using SQLite queries.")

# ----------------------------
# Connect to Database
# ----------------------------
conn = sqlite3.connect("sql/sales.db")

# ----------------------------
# 1. Revenue, Cost & Contribution Margin per Customer
# ----------------------------
st.header("1️⃣ Revenue, Cost & Contribution Margin per Customer")

query1 = """
SELECT
    customer_id,
    ROUND(SUM(sales), 2) AS Revenue,
    ROUND(SUM(cost), 2) AS Cost,
    ROUND(SUM(sales - cost), 2) AS Contribution_Margin
FROM sales_orders
GROUP BY customer_id
ORDER BY Revenue DESC;
"""

df1 = pd.read_sql(query1, conn)
st.dataframe(df1, use_container_width=True)

# ----------------------------
# 2. Top 3 Customers by Revenue in Each Region
# ----------------------------
st.header("2️⃣ Top 3 Customers by Revenue in Each Region")

query2 = """
WITH RankedCustomers AS (
    SELECT
        region,
        customer_id,
        SUM(sales) AS Revenue,
        ROW_NUMBER() OVER (
            PARTITION BY region
            ORDER BY SUM(sales) DESC
        ) AS rank_num
    FROM sales_orders
    GROUP BY region, customer_id
)

SELECT
    region,
    customer_id,
    ROUND(Revenue, 2) AS Revenue
FROM RankedCustomers
WHERE rank_num <= 3
ORDER BY region, Revenue DESC;
"""

df2 = pd.read_sql(query2, conn)
st.dataframe(df2, use_container_width=True)

# ----------------------------
# 3. Month-over-Month Revenue Trend
# ----------------------------
st.header("3️⃣ Month-over-Month Revenue Trend")

query3 = """
SELECT
    strftime('%Y-%m', order_date) AS Month,
    ROUND(SUM(sales), 2) AS Revenue
FROM sales_orders
GROUP BY Month
ORDER BY Month;
"""

df3 = pd.read_sql(query3, conn)

st.dataframe(df3, use_container_width=True)
st.line_chart(df3.set_index("Month"))

# ----------------------------
# 4. Lowest Margin Customers & Products Driving Loss
# ----------------------------
st.header("4️⃣ 10 Lowest Margin Customers & Products Driving Loss")

query4 = """
SELECT
    customer_id,
    product,
    ROUND(SUM(sales - cost), 2) AS Margin
FROM sales_orders
GROUP BY customer_id, product
ORDER BY Margin ASC
LIMIT 10;
"""

df4 = pd.read_sql(query4, conn)
st.dataframe(df4, use_container_width=True)

# ----------------------------
# Summary Metrics
# ----------------------------
st.header("📊 Overall Summary")

summary_query = """
SELECT
    ROUND(SUM(sales), 2) AS Total_Revenue,
    ROUND(SUM(cost), 2) AS Total_Cost,
    ROUND(SUM(sales - cost), 2) AS Total_Margin,
    COUNT(DISTINCT customer_id) AS Total_Customers
FROM sales_orders;
"""

summary = pd.read_sql(summary_query, conn)

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Revenue", f"${summary['Total_Revenue'][0]:,.2f}")
col2.metric("💸 Cost", f"${summary['Total_Cost'][0]:,.2f}")
col3.metric("📈 Margin", f"${summary['Total_Margin'][0]:,.2f}")
col4.metric("👥 Customers", int(summary["Total_Customers"][0]))

# ----------------------------
# Close Connection
# ----------------------------
conn.close()