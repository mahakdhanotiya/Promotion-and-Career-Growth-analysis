import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('../data/employee_data.csv')

st.title("📊 Detailed Analysis")

fig = px.histogram(df, x="Department", color="Promoted",
                   title="Promotion by Department")

st.plotly_chart(fig, use_container_width=True)