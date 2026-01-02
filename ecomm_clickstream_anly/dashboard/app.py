import streamlit as st
import pandas as pd

st.set_page_config(page_title="E-Commerce Clickstream Analytics", layout="wide")

st.title("🛒 E-Commerce Clickstream Analytics Dashboard")

# Load data
try:
    df = pd.read_csv("data/processed/metrics.csv")
except FileNotFoundError:
    st.error("❌ Metrics file not found. Please run ETL and analytics scripts first.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Total Products", len(df))
col2.metric("Average Conversion Rate", f"{df['conversion_rate'].mean():.2%}")
col3.metric("Total Purchases", int(df["purchase"].sum()))

st.subheader("🏆 Top 10 Products by Purchases")
st.dataframe(df.sort_values("purchase", ascending=False).head(10))

st.subheader("📊 Conversion Rate per Product")
st.bar_chart(df.set_index("product_id")["conversion_rate"])
