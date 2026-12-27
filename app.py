
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl Analytics")
st.caption("Night Delivery Performance | Business Intelligence Dashboard")

# Load data
@st.cache_data
def load_data():
    orders = pd.read_csv("https://huggingface.co/datasets/dharanika2301/zippto-night-owl-data/resolve/main/dashboard_orders.csv")
    fixed = pd.read_csv("fixed_cost_by_city_date.csv")

    orders["created_at_ist"] = pd.to_datetime(
        orders["created_at_ist"], utc=True
    )
    orders["order_date"] = orders["created_at_ist"].dt.date
    orders["week"] = orders["week"].astype(int)
    fixed["date"] = pd.to_datetime(fixed["date"]).dt.date
    fixed["week"] = (
        (pd.to_datetime(fixed["date"]) -
         pd.Timestamp("2026-09-28")).dt.days // 7
    ) + 1

    return orders, fixed

try:
    orders, fixed = load_data()
except Exception as e:
    st.error(f"Could not load dashboard CSV files: {e}")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = sorted(orders["city"].dropna().unique())
hours = sorted(orders["hour_band"].dropna().unique())
weeks = sorted(orders["week"].dropna().unique())
groups = sorted(orders["experiment_group"].dropna().unique())

selected_cities = st.sidebar.multiselect(
    "Select City", cities, default=cities
)
selected_hours = st.sidebar.multiselect(
    "Select Hour Band", hours, default=hours
)
selected_weeks = st.sidebar.multiselect(
    "Select Week", weeks, default=weeks
)
selected_groups = st.sidebar.multiselect(
    "Experiment Group", groups, default=groups
)

# Apply filters
df = orders[
    orders["city"].isin(selected_cities)
    & orders["hour_band"].isin(selected_hours)
    & orders["week"].isin(selected_weeks)
    & orders["experiment_group"].isin(selected_groups)
].copy()

if df.empty:
    st.warning("No orders match the selected filters.")
    st.stop()

# Fixed cost calculation
# Fixed store costs are not assigned to experiment groups.
experiment_filter_active = len(selected_groups) != len(groups)
night_filter_active = any(
    h == "Night (00-03)" for h in selected_hours
)

if experiment_filter_active or not night_filter_active:
    fixed_cost = 0
else:
    selected_fixed = fixed[
        fixed["city"].isin(selected_cities)
        & fixed["week"].isin(selected_weeks)
    ]
    fixed_cost = selected_fixed["fixed_cost"].sum()

variable_contribution = df["variable_contribution"].sum()
fully_loaded_contribution = variable_contribution - fixed_cost

if experiment_filter_active:
    contribution_label = "Variable Contribution / Order"
    contribution_per_order = variable_contribution / len(df)
else:
    contribution_label = "Fully Loaded Contribution / Order"
    contribution_per_order = fully_loaded_contribution / len(df)

# KPI calculations
total_orders = len(df)
total_gmv = df["gmv"].sum()
aov = total_gmv / total_orders

customer_orders = df.groupby("customer_id").size()
repeat_rate = (customer_orders.ge(2).mean() * 100)

on_time_rate = df["on_time"].mean() * 100

# KPI cards
st.subheader("Business Performance")

c1, c2, c3 = st.columns(3)
c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("Total GMV", f"₹{total_gmv:,.0f}")
c3.metric("Average Order Value", f"₹{aov:,.2f}")

c4, c5, c6 = st.columns(3)
c4.metric(contribution_label, f"₹{contribution_per_order:,.2f}")
c5.metric("Repeat Customer Rate", f"{repeat_rate:.2f}%")
c6.metric("On-Time Delivery", f"{on_time_rate:.2f}%")

if experiment_filter_active:
    st.info(
        "Experiment group filter is active. Contribution excludes "
        "fixed store costs to avoid allocating them to experiment groups."
    )

st.divider()

# Hourly performance
st.subheader("Orders by Hour")
hourly = df.groupby("hour").size().reset_index(name="orders")
fig_hour = px.bar(
    hourly, x="hour", y="orders",
    labels={"hour": "Hour of Day", "orders": "Orders"},
    title="Order Volume by Hour"
)
st.plotly_chart(fig_hour, use_container_width=True)

# City performance
st.subheader("City Performance")
city_data = df.groupby("city").agg(
    Orders=("order_id", "count"),
    GMV=("gmv", "sum"),
    Average_AOV=("gmv", "mean")
).reset_index()

fig_city = px.bar(
    city_data, x="city", y="Orders",
    title="Orders by City"
)
st.plotly_chart(fig_city, use_container_width=True)

# Weekly trend
st.subheader("Weekly Order Trend")
weekly = df.groupby("week").size().reset_index(name="orders")
fig_week = px.line(
    weekly, x="week", y="orders", markers=True,
    title="Weekly Orders"
)
st.plotly_chart(fig_week, use_container_width=True)

# Experiment comparison
st.subheader("Experiment Group Comparison")
experiment_data = df.groupby("experiment_group").agg(
    Orders=("order_id", "count"),
    GMV=("gmv", "sum"),
    Variable_Contribution=("variable_contribution", "sum")
).reset_index()

st.dataframe(experiment_data, use_container_width=True)

# Order drill-down
# Order drill-down
st.subheader("Order Details")

display_columns = [
    "order_id",
    "customer_id",
    "city",
    "hour",
    "hour_band",
    "week",
    "gmv",
    "experiment_group",
    "delivered_minutes",
    "promised_minutes",
    "on_time"
]

sorted_df = df.sort_values(
    "created_at_ist",
    ascending=False
)

st.dataframe(
    sorted_df[display_columns],
    use_container_width=True,
    hide_index=True
)
