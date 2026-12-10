"""Maven Toys — interactive sales & inventory dashboard.

Companion app to the Power BI analysis in this repository. Loads the Maven
Analytics "Mexico Toy Sales" CSVs that live next to this file and lets the
user filter by product category, store location, and date range.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE = Path(__file__).parent

st.set_page_config(page_title="Maven Toys Analytics", layout="wide")
st.title("Maven Toys — Sales & Expansion Analytics")
st.caption(
    "Interactive companion to the Power BI dashboard: where to expand, "
    "what to stock, and when sales peak."
)


@st.cache_data
def load_data() -> pd.DataFrame:
    sales = pd.read_csv(BASE / "sales.csv")
    products = pd.read_csv(BASE / "products.csv")
    stores = pd.read_csv(BASE / "stores.csv")

    sales.columns = [c.strip() for c in sales.columns]
    products.columns = [c.strip() for c in products.columns]
    stores.columns = [c.strip() for c in stores.columns]

    df = sales.merge(products, on="Product_ID", how="left").merge(
        stores, on="Store_ID", how="left"
    )
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Revenue"] = df["Units"] * df["Product_Price"]
    df["Profit"] = df["Units"] * (df["Product_Price"] - df["Product_Cost"])
    return df.dropna(subset=["Date"])


try:
    df = load_data()
except Exception as exc:  # keep the app honest if the schema drifts
    st.error(f"Could not load the Maven Toys CSVs next to app.py: {exc}")
    st.stop()

# ---------------------------------------------------------------- filters
st.sidebar.header("Filters")

categories = sorted(df["Product_Category"].dropna().unique())
sel_categories = st.sidebar.multiselect(
    "Product categories", categories, default=categories
)

locations = sorted(df["Store_Location"].dropna().unique())
sel_locations = st.sidebar.multiselect(
    "Store locations", locations, default=locations
)

min_date, max_date = df["Date"].min(), df["Date"].max()
date_range = st.sidebar.date_input(
    "Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date
)

mask = (
    df["Product_Category"].isin(sel_categories)
    & df["Store_Location"].isin(sel_locations)
)
if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    mask &= df["Date"].between(start, end)

view = df[mask]

if view.empty:
    st.warning("No rows match the current filters — widen the selection.")
    st.stop()

# ------------------------------------------------------------------- KPIs
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total orders", f"{len(view):,}")
k2.metric("Total revenue", f"${view['Revenue'].sum():,.0f}")
k3.metric("Total profit", f"${view['Profit'].sum():,.0f}")
k4.metric("Units sold", f"{view['Units'].sum():,}")

# ----------------------------------------------------------------- charts
monthly = (
    view.set_index("Date")
    .resample("ME")[["Revenue", "Profit"]]
    .sum()
    .reset_index()
)
st.plotly_chart(
    px.line(
        monthly,
        x="Date",
        y=["Revenue", "Profit"],
        title="Monthly revenue and profit — seasonality drives expansion timing",
    ),
    use_container_width=True,
)

left, right = st.columns(2)

by_category = (
    view.groupby("Product_Category", as_index=False)
    .agg(Orders=("Sale_ID", "count"), Revenue=("Revenue", "sum"))
    .sort_values("Orders", ascending=False)
)
left.plotly_chart(
    px.bar(
        by_category,
        x="Product_Category",
        y="Orders",
        title="Orders by product category",
    ),
    use_container_width=True,
)

by_location = (
    view.groupby("Store_Location", as_index=False)
    .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"))
    .sort_values("Revenue", ascending=False)
)
right.plotly_chart(
    px.bar(
        by_location,
        x="Store_Location",
        y="Revenue",
        title="Revenue by store location type",
    ),
    use_container_width=True,
)

# ------------------------------------------------------------ store table
st.subheader("Store performance")
store_table = (
    view.groupby(["Store_Name", "Store_City", "Store_Location"], as_index=False)
    .agg(
        Orders=("Sale_ID", "count"),
        Units=("Units", "sum"),
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
    )
    .sort_values("Revenue", ascending=False)
)
st.dataframe(store_table, use_container_width=True, hide_index=True)

st.caption(
    "Data: Maven Analytics — Mexico Toy Sales (sales, products, stores, "
    "inventory). Revenue = Units × Price; Profit = Units × (Price − Cost)."
)
