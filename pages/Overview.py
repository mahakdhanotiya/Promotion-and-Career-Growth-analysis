import streamlit as st
import pandas as pd

df = pd.read_csv('../data/employee_data.csv')

st.title("📊 Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", len(df))
col2.metric("Promotion Rate", f"{df['Promoted'].mean()*100:.1f}%")
col3.metric("Avg Salary", f"₹{df['Salary'].mean():,.0f}")