import streamlit as st
import pandas as pd

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# TITLE
# -------------------------------
st.title("📊 Sales Performance Dashboard")
st.markdown("Analyze Sales, Profit, Products, and Regions")

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("sales_data.csv")

# Create Sales Column
df["Sales"] = df["Quantity"] * df["Price"]

# Convert Date Column
df["Date"] = pd.to_datetime(df["Date"])

# -------------------------------
# SIDEBAR FILTERS
# -------------------------------
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

product = st.sidebar.multiselect(
    "Select Product",
    options=df["Product"].unique(),
    default=df["Product"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Product"].isin(product))
]

# -------------------------------
# KPI SECTION
# -------------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].count()
avg_sales = filtered_df["Sales"].mean()

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Sales",
    f"₹{total_sales:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Total Orders",
    total_orders
)

col4.metric(
    "Average Sales",
    f"₹{avg_sales:,.0f}"
)

st.divider()

# -------------------------------
# DATASET VIEW
# -------------------------------
st.subheader("📋 Sales Dataset")
st.dataframe(filtered_df, use_container_width=True)

st.divider()

# -------------------------------
# REGION WISE SALES
# -------------------------------
st.subheader("🌍 Region Wise Sales")

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(region_sales)

# -------------------------------
# PRODUCT WISE SALES
# -------------------------------
st.subheader("📦 Product Wise Sales")

product_sales = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(product_sales)

# -------------------------------
# MONTHLY SALES TREND
# -------------------------------
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby(
        filtered_df["Date"].dt.to_period("M")
    )["Sales"]
    .sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

st.line_chart(monthly_sales)

# -------------------------------
# PROFIT ANALYSIS
# -------------------------------
st.subheader("💰 Profit Analysis")

profit_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
)

st.bar_chart(profit_region)

# -------------------------------
# TOP CUSTOMERS
# -------------------------------
st.subheader("🏆 Top Customers")

top_customers = (
    filtered_df.groupby("Customer")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

st.dataframe(
    top_customers.reset_index(),
    use_container_width=True
)

# -------------------------------
# SUMMARY
# -------------------------------
st.subheader("📊 Business Insights")

best_region = region_sales.idxmax()
best_product = product_sales.idxmax()

st.success(f"Highest Sales Region: {best_region}")
st.success(f"Best Selling Product: {best_product}")

# -------------------------------
# DOWNLOAD DATA
# -------------------------------
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)