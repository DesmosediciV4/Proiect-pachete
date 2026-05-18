from __future__ import annotations

import streamlit as st

from utils import load_data, sidebar_filters


st.set_page_config(page_title="eMAG Analytics", page_icon="🛒", layout="wide")

st.title("Analiza activitatii eMAG")
st.caption("Proiect pentru disciplina Pachete Software")

st.markdown(
    """
    Aplicatia urmareste activitatea comerciala a companiei eMAG pe baza unui set de date simulat realist.
    Obiectivul este identificarea performantelor comerciale si a posibilitatilor de extindere.
    """
)

df = load_data()
filtered = sidebar_filters(df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Comenzi", f"{len(filtered):,}".replace(",", "."))
col2.metric("Vanzari totale", f"{filtered['order_value'].sum():,.0f} RON".replace(",", "."))
col3.metric("Valoare medie comanda", f"{filtered['order_value'].mean():.0f} RON")
col4.metric("Rata retur", f"{filtered['returned'].mean() * 100:.1f}%")

st.subheader("Definirea problemei")
st.write(
    """
    Analiza urmareste identificarea categoriilor de produse, a oraselor si a segmentelor de clienti
    care contribuie cel mai mult la vanzari, precum si factorii care influenteaza retururile si satisfactia.
    """
)

st.subheader("Variabile utilizate")
st.dataframe(filtered.head(10), use_container_width=True)

with st.expander("Exemplu de accesare cu loc si iloc"):
    st.write("Primele 3 randuri si 4 coloane cu iloc:")
    st.dataframe(filtered.iloc[:3, :4], use_container_width=True)
    st.write("Comenzi din Bucuresti cu valoare peste 3000 RON prin loc:")
    st.dataframe(
        filtered.loc[(filtered["city"] == "Bucuresti") & (filtered["order_value"] > 3000), ["order_id", "city", "product_category", "order_value"]].head(10),
        use_container_width=True,
    )

st.info("Navigheaza in paginile din stanga pentru vizualizari, segmentare si modelare statistica.")
