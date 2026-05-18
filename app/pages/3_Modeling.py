from __future__ import annotations

import pandas as pd
import plotly.express as px
import statsmodels.api as sm
import streamlit as st
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

from utils import encode_for_analysis, load_data, sidebar_filters


st.title("Modelare statistica")

df = load_data()
filtered = sidebar_filters(df)

analysis_df = filtered.copy()
encoded = encode_for_analysis(analysis_df)

st.subheader("Regresie logistica pentru retur")
X = encoded[["customer_age", "quantity", "unit_price", "discount_pct", "delivery_time_days", "rating"]]
y = analysis_df["returned"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
pred = model.predict(X_test)

col1, col2, col3 = st.columns(3)
col1.metric("Accuracy", f"{accuracy_score(y_test, pred):.2f}")
col2.metric("Precision", f"{precision_score(y_test, pred, zero_division=0):.2f}")
col3.metric("Recall", f"{recall_score(y_test, pred, zero_division=0):.2f}")

cm = confusion_matrix(y_test, pred)
cm_df = pd.DataFrame(cm, index=["Actual 0", "Actual 1"], columns=["Pred 0", "Pred 1"])
st.dataframe(cm_df, use_container_width=True)

st.subheader("Regresie multipla cu statsmodels")
regression_data = analysis_df[["order_value", "quantity", "unit_price", "discount_pct", "delivery_time_days", "rating", "customer_age"]]
X_reg = sm.add_constant(regression_data.drop(columns="order_value"))
y_reg = regression_data["order_value"]
ols_model = sm.OLS(y_reg, X_reg).fit()

coefficients = pd.DataFrame(
    {"coeficient": ols_model.params, "p_value": ols_model.pvalues}
).reset_index().rename(columns={"index": "variabila"})
st.dataframe(coefficients, use_container_width=True)

fig = px.scatter(
    analysis_df,
    x="discount_pct",
    y="order_value",
    color="returned_label",
    trendline="ols",
    title="Legatura dintre discount si valoarea comenzii",
)
st.plotly_chart(fig, use_container_width=True)

st.write(f"R-squared regresie multipla: `{ols_model.rsquared:.3f}`")

st.subheader("Interpretare economica")
st.write(
    """
    Modelarea arata in ce masura discountul, pretul, cantitatea si timpul de livrare influenteaza valoarea comenzilor si probabilitatea de retur.
    Rezultatele pot sustine politici de pret, logistica si campanii promotionale mai eficiente.
    """
)
