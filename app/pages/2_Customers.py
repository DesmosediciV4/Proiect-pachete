from __future__ import annotations

import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from utils import load_data, sidebar_filters


st.title("Segmentarea clientilor")

df = load_data()
filtered = sidebar_filters(df)

customer_summary = (
    filtered.groupby("customer_id", as_index=False)
    .agg(
        total_spent=("order_value", "sum"),
        orders=("order_id", "count"),
        avg_rating=("rating", "mean"),
        avg_discount=("discount_pct", "mean"),
        avg_delivery=("delivery_time_days", "mean"),
    )
)

features = customer_summary[["total_spent", "orders", "avg_rating", "avg_discount", "avg_delivery"]]
scaled = StandardScaler().fit_transform(features)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
customer_summary["cluster"] = kmeans.fit_predict(scaled).astype(str)

fig = px.scatter(
    customer_summary,
    x="orders",
    y="total_spent",
    color="cluster",
    size="avg_rating",
    hover_data=["customer_id", "avg_discount", "avg_delivery"],
    title="Clusterizare clienti cu scikit-learn",
)
st.plotly_chart(fig, use_container_width=True)

cluster_stats = customer_summary.groupby("cluster", as_index=False).mean(numeric_only=True)
st.dataframe(cluster_stats, use_container_width=True)

age_group_sales = (
    filtered.groupby("age_group", as_index=False)["order_value"]
    .sum()
    .sort_values("order_value", ascending=False)
)
fig = px.pie(age_group_sales, names="age_group", values="order_value", title="Contributia grupelor de varsta la vanzari")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Interpretare economica")
st.write(
    """
    Segmentarea evidentiaza clienti cu valoare ridicata si frecventa mare, clienti ocazionali si clienti sensibili la discount.
    Pentru extindere, eMAG poate personaliza campanii pentru segmentul cu cheltuieli mari si poate creste retentia pentru segmentul ocazional.
    """
)
