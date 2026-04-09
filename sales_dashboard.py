import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set page config
st.set_page_config(page_title="Sales Dashboard", layout="wide")

# Title
st.title("📊 Sales Dashboard")

# Sample Data
data = {
    # Use 'ME' instead of 'M' for month-end in pandas >=2.x
    "Date": pd.date_range(start="2026-01-01", periods=12, freq="ME"),
    "Product": ["A","B","C","A","B","C","A","B","C","A","B","C"],
    "Category": ["Electronics","Furniture","Clothing","Electronics","Furniture","Clothing",
                 "Electronics","Furniture","Clothing","Electronics","Furniture","Clothing"],
    "Sales": [1200, 1500, 800, 1300, 1600, 900, 1250, 1550, 850, 1400, 1700, 950]
}

df = pd.DataFrame(data)

# Sidebar filters
st.sidebar.header("Filters")
categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)
df_filtered = df[df["Category"].isin(categories)]

# KPIs
total_sales = df_filtered["Sales"].sum()
average_sales = df_filtered["Sales"].mean()
max_sale = df_filtered["Sales"].max()

st.metric(label="Total Sales", value=f"${total_sales}")
st.metric(label="Average Sales", value=f"${average_sales:.2f}")
st.metric(label="Highest Sale", value=f"${max_sale}")

st.markdown("---")

# Sales by Category
st.subheader("Sales by Category")
category_sales = df_filtered.groupby("Category")["Sales"].sum().reset_index()
fig1, ax1 = plt.subplots()
sns.barplot(x="Category", y="Sales", data=category_sales, ax=ax1, palette="viridis")
ax1.set_ylabel("Total Sales ($)")
st.pyplot(fig1)

st.markdown("---")

# Monthly Sales Trend
st.subheader("Monthly Sales Trend")
monthly_sales = df_filtered.groupby("Date")["Sales"].sum().reset_index()
fig2, ax2 = plt.subplots()
sns.lineplot(x="Date", y="Sales", data=monthly_sales, marker="o", ax=ax2)
ax2.set_ylabel("Sales ($)")
st.pyplot(fig2)