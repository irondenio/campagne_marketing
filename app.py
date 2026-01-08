import streamlit as st
import pandas as pd
from kpi_engine import compute_kpis
from recommendation_engine import generate_recommendations

st.image("image/copyrights.png", caption="© 2026 ", width=100)

st.set_page_config(page_title="Analyse Marketing", layout="wide")

st.title("📊 Analyse automatisée des campagnes marketing")
st.markdown("***-Version 1.0***")

st.subheader("Auteur : Anthony DJOUMBISSI")

# Chargement des données
df = pd.read_csv("data/campagnes_marketing.csv", parse_dates=["date"])

# Calcul KPI
df = compute_kpis(df)
df["recommandation"] = df.apply(generate_recommendations, axis=1)

# Filtres
st.sidebar.header("Filtres")
canal = st.sidebar.multiselect("Canal", df["canal"].unique(), df["canal"].unique())
df = df[df["canal"].isin(canal)]

# KPI globaux
col1, col2, col3, col4 = st.columns(4)
col1.metric("ROI moyen", f"{df['roi'].mean():.2%}")
col2.metric("CPA moyen", f"{df['cpa'].mean():.2f}")
col3.metric(
    "Conversions",
    f"{int(df['conversions'].sum()):,}"
)

col4.metric("Revenus", f"{df['revenus'].sum():,.0f}")

# Analyse par campagne
st.subheader("Performance par campagne")
st.dataframe(df[[
    "date", "campagne", "canal", "cout",
    "sessions", "conversions", "revenus",
    "roi", "cpa", "recommandation"
]])

# Visualisations
st.subheader("ROI par campagne")
st.bar_chart(df.groupby("campagne")["roi"].mean())

st.subheader("Conversions dans le temps")
st.line_chart(df.groupby("date")["conversions"].sum())

# Recommandations prioritaires
st.subheader("Recommandations automatiques")
alerts = df[df["roi"] < 0]
st.warning(f"{len(alerts)} campagnes avec ROI négatif")
st.dataframe(alerts[["campagne", "roi", "recommandation"]])
