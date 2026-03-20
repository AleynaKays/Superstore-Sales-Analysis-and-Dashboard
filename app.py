import streamlit as st
import plotly.express as px
from src.preprocess import load_data

st.set_page_config(page_title="Superstore Dashboard", layout="wide")

df = load_data()

st.title("Superstore Sales Dashboard")

# --- Date filter (filtered_df burada tanımlanıyor) ---
min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.date_input("Order Date Range", value=(min_date, max_date))

# Streamlit bazen tek tarih döndürebilir; güvenli hale getirelim
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

filtered_df = df[
    (df["Order Date"].dt.date >= start_date) &
    (df["Order Date"].dt.date <= end_date)
]
# --- Region filter ---
regions = ["All"] + sorted(df["Region"].dropna().unique().tolist())
region = st.selectbox("Region", regions)

if region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == region]

st.caption(f"Filtered rows: {len(filtered_df):,} / {len(df):,}")

# --- KPI ---
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"{filtered_df['Sales'].sum():,.2f}")
c2.metric("Total Profit", f"{filtered_df['Profit'].sum():,.2f}")
c3.metric("Orders", f"{filtered_df['Order ID'].nunique():,}")
c4.metric("Customers", f"{filtered_df['Customer ID'].nunique():,}")

# Download filtered data
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download filtered data as CSV",
    data=csv,
    file_name="superstore_filtered.csv",
    mime="text/csv",
)

# --- Chart ---
cat = (
    filtered_df.groupby("Category", as_index=False)["Sales"].sum()
    .sort_values("Sales", ascending=False)
)
fig = px.bar(cat, x="Category", y="Sales", title="Sales by Category")
st.plotly_chart(fig, use_container_width=True)

sub = (
    filtered_df.groupby("Sub-Category", as_index=False)["Sales"].sum()
    .sort_values("Sales", ascending=False)
    .head(10)
)

fig2 = px.bar(sub, x="Sub-Category", y="Sales", title="Top 10 Sub-Categories by Sales")
st.plotly_chart(fig2, use_container_width=True)

monthly = (
    filtered_df.set_index("Order Date")
    .resample("M")["Sales"].sum()
    .reset_index()
)

fig3 = px.line(monthly, x="Order Date", y="Sales", title="Monthly Sales Trend")
st.plotly_chart(fig3, use_container_width=True)

