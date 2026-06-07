import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Health Dashboard")

df = pd.read_csv("dataset/health_data.csv")

st.dataframe(df)

fig = px.histogram(
    df,
    x="Risk",
    title="Risk Distribution"
)

st.plotly_chart(fig)