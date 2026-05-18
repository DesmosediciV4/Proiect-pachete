from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from utils import load_data, sidebar_filters


st.title("Performanta comerciala")

df = load_data()
filtered = sidebar_filters(df)

sales_by_month = filtered.groupby("month", as_index=False)["order_value"].sum()
sales_by_category = filtered.groupby("product_category", as_index=False)["order_value"].sum().sort_values("order_value", ascending=False)
sales_by_city = filtered.groupby("city", as_index=False)["order_value"].sum().sort_values("order_value", ascending=False)

col1, col2 = st.columns(2)
with col1:
    fig = px.line(sales_by_month, x="month", y="order_value", markers=True, title="Evolutia vanzarilor lunare")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.bar(sales_by_category, x="product_category", y="order_value", color="product_category", title="Vanzari pe categorii")
    st.plotly_chart(fig, use_container_width=True)

fig = px.bar(sales_by_city, x="city", y="order_value", color="city", title="Vanzari pe orase")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Agregari si statistici in pandas")
summary = (
    filtered.groupby(["city", "product_category"])
    .agg(
        total_sales=("order_value", "sum"),
        avg_order=("order_value", "mean"),
        orders=("order_id", "count"),
        return_rate=("returned", "mean"),
    )
    .reset_index()
    .sort_values("total_sales", ascending=False)
)
st.dataframe(summary.head(15), use_container_width=True)

st.subheader("Concluzie economica")
top_city = sales_by_city.iloc[0]["city"] if not sales_by_city.empty else "N/A"
top_category = sales_by_category.iloc[0]["product_category"] if not sales_by_category.empty else "N/A"
st.write(
    f"Cele mai bune rezultate apar in ` {top_city} ` si in categoria ` {top_category} `. "
    "Aceste zone pot sustine campanii comerciale suplimentare si extinderea sortimentului."
)
