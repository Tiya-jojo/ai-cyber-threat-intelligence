import streamlit as st
import pandas as pd

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Cyber Threat Intelligence Dashboard",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("Cyber Threat Intelligence Dashboard")
st.write("A simplified AI-based dashboard for cyber threat analysis")

# -----------------------------
# Load dataset
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("final_threat_intelligence.csv")

df = load_data()

# -----------------------------
# Overview metrics
# -----------------------------
st.subheader("Overview")

col1, col2 = st.columns(2)
col1.metric("Total Threat Articles", len(df))
col2.metric("Number of Sources", df["source"].nunique())

# -----------------------------
# Threat category distribution
# -----------------------------
st.subheader("Threat Categories (ML Classification)")

threat_counts = df["predicted_threat"].value_counts()
st.bar_chart(threat_counts)

# -----------------------------
# Risk score analysis
# -----------------------------
st.subheader("Average Risk Score per Threat Type")

avg_risk = df.groupby("predicted_threat")["risk_score"].mean()
st.bar_chart(avg_risk)

# -----------------------------
# Threat articles table (STABLE & PROFESSIONAL)
# -----------------------------
st.subheader("Threat Articles")

table_df = df[["source", "title", "link", "predicted_threat", "risk_score"]].copy()

st.dataframe(
    table_df,
    use_container_width=True,
    column_config={
        "link": st.column_config.LinkColumn(
            label="Article Link",
            help="Click to open the original article",
            display_text="Open"
        )
    }
)

