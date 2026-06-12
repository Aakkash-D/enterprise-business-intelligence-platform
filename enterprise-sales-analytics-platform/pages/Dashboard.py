import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

st.title("📊 Enterprise Sales Dashboard")

# -----------------------------
# Load Data
# -----------------------------

conn = sqlite3.connect("sql/sales.db")

df = pd.read_sql("SELECT * FROM sales_orders", conn)

conn.close()

# -----------------------------
# Sidebar Filters
# -----------------------------

st.sidebar.header("Filters")

regions = ["All"] + sorted(df["region"].unique().tolist())
categories = ["All"] + sorted(df["category"].unique().tolist())

selected_region = st.sidebar.selectbox("Region", regions)
selected_category = st.sidebar.selectbox("Category", categories)

filtered = df.copy()

if selected_region != "All":
    filtered = filtered[filtered["region"] == selected_region]

if selected_category != "All":
    filtered = filtered[filtered["category"] == selected_category]

# -----------------------------
# Handle Empty Data
# -----------------------------

if filtered.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# -----------------------------
# KPI Cards
# -----------------------------

total_revenue = filtered["sales"].sum()
total_cost = filtered["cost"].sum()
margin = total_revenue - total_cost
margin_pct = (margin / total_revenue) * 100 if total_revenue else 0
customers = filtered["customer_id"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Revenue", f"${total_revenue:,.2f}")
c2.metric("📈 Margin", f"${margin:,.2f}")
c3.metric("📊 Margin %", f"{margin_pct:.2f}%")
c4.metric("👥 Customers", customers)

# -----------------------------
# Revenue Trend
# -----------------------------

st.subheader("Revenue Trend")

trend = (
    filtered.groupby("order_date")["sales"]
    .sum()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(8,4))
ax.plot(trend["order_date"], trend["sales"])
ax.set_xlabel("Order Date")
ax.set_ylabel("Revenue")

st.pyplot(fig)

# -----------------------------
# Top Customers
# -----------------------------

st.subheader("Top 10 Customers")

top_customers = (
    filtered.groupby("customer_id")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig2, ax2 = plt.subplots(figsize=(8,4))
top_customers.plot(kind="bar", ax=ax2)

st.pyplot(fig2)

# -----------------------------
# Margin by Category
# -----------------------------

st.subheader("Margin by Category")

filtered["margin"] = filtered["sales"] - filtered["cost"]

margin_cat = (
    filtered.groupby("category")["margin"]
    .sum()
)

fig3, ax3 = plt.subplots(figsize=(8,4))
margin_cat.plot(kind="bar", ax=ax3)

st.pyplot(fig3)

# -----------------------------
# Business Insight
# -----------------------------

worst = (
    filtered.groupby("region")["margin"]
    .sum()
    .idxmin()
)

st.info(
    f"💡 Insight: The **{worst}** region currently has the lowest overall margin and may require pricing or discount review."
)