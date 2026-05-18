from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "emag_orders.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, parse_dates=["order_date"])
    df["customer_age"] = df["customer_age"].fillna(df["customer_age"].median())
    df["rating"] = df["rating"].fillna(df.groupby("delivery_type")["rating"].transform("median"))
    df["rating"] = df["rating"].fillna(df["rating"].median())
    df["delivery_time_days"] = df["delivery_time_days"].fillna(df["delivery_time_days"].median())
    df["returned_label"] = df["returned"].map({0: "Nu", 1: "Da"})
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["age_group"] = pd.cut(
        df["customer_age"],
        bins=[17, 24, 34, 44, 54, 70],
        labels=["18-24", "25-34", "35-44", "45-54", "55+"],
    )
    return df


def sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Filtre")
    selected_cities = st.sidebar.multiselect("Orase", sorted(df["city"].unique()), default=sorted(df["city"].unique()))
    selected_categories = st.sidebar.multiselect(
        "Categorii",
        sorted(df["product_category"].unique()),
        default=sorted(df["product_category"].unique()),
    )
    selected_tiers = st.sidebar.multiselect(
        "Tip client",
        sorted(df["loyalty_tier"].unique()),
        default=sorted(df["loyalty_tier"].unique()),
    )
    date_min = df["order_date"].min().date()
    date_max = df["order_date"].max().date()
    selected_dates = st.sidebar.date_input("Perioada", value=(date_min, date_max), min_value=date_min, max_value=date_max)

    filtered = df[
        df["city"].isin(selected_cities)
        & df["product_category"].isin(selected_categories)
        & df["loyalty_tier"].isin(selected_tiers)
    ]

    if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
        start_date, end_date = selected_dates
        filtered = filtered[filtered["order_date"].between(pd.Timestamp(start_date), pd.Timestamp(end_date))]

    return filtered


def encode_for_analysis(df: pd.DataFrame):
    encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    categorical = df[["city", "product_category", "payment_method", "delivery_type", "loyalty_tier"]]
    encoded = encoder.fit_transform(categorical)
    encoded_df = pd.DataFrame(encoded, columns=encoder.get_feature_names_out(categorical.columns), index=df.index)

    numeric = df[["customer_age", "quantity", "unit_price", "discount_pct", "delivery_time_days", "rating"]]
    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(numeric)
    scaled_df = pd.DataFrame(scaled, columns=[f"scaled_{col}" for col in numeric.columns], index=df.index)
    return pd.concat([numeric, encoded_df, scaled_df], axis=1)
