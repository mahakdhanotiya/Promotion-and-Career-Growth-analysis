import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier

# Page config
st.set_page_config(page_title="Career Growth Dashboard", layout="wide")

# Load data
df = pd.read_csv('../data/employee_data.csv')

# Sidebar filters
st.sidebar.header("🔍 Filters")

department = st.sidebar.multiselect(
    "Select Department",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

salary_range = st.sidebar.slider(
    "Salary Range",
    int(df["Salary"].min()),
    int(df["Salary"].max()),
    (int(df["Salary"].min()), int(df["Salary"].max()))
)

# Apply filters
filtered_df = df[
    (df["Department"].isin(department)) &
    (df["Gender"].isin(gender)) &
    (df["Salary"].between(salary_range[0], salary_range[1]))
]

# Title
st.title("🚀 Promotion & Career Growth Dashboard (PRO)")

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Employees", len(filtered_df))
col2.metric("Promotion Rate", f"{filtered_df['Promoted'].mean()*100:.1f}%")
col3.metric("Avg Salary", f"₹{filtered_df['Salary'].mean():,.0f}")

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

with col1:
    fig = px.histogram(filtered_df, x="Department", color="Promoted",
                       title="Promotion by Department", barmode="group")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.box(filtered_df, x="Promoted", y="Salary",
                 title="Salary vs Promotion", color="Promoted")
    st.plotly_chart(fig, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    fig = px.scatter(filtered_df, x="Experience", y="Salary",
                     color="Promoted", size="PerformanceScore",
                     title="Experience vs Salary")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(filtered_df.groupby("Department")["Promoted"].mean().reset_index(),
                 x="Department", y="Promoted",
                 title="Promotion Rate by Department")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# 🤖 ML Model
st.subheader("🤖 Promotion Prediction")

X = df[['Age','Experience','Salary','PerformanceScore','TrainingHours']]
y = df['Promoted']

model = RandomForestClassifier()
model.fit(X, y)

# User inputs
age = st.slider("Age", 20, 60, 30)
exp = st.slider("Experience", 0, 20, 5)
salary = st.slider("Salary", 30000, 100000, 50000)
performance = st.slider("Performance Score", 1, 5, 3)
training = st.slider("Training Hours", 10, 60, 25)

if st.button("Predict Promotion"):
    prediction = model.predict([[age, exp, salary, performance, training]])
    if prediction[0] == 1:
        st.success("✅ High chance of Promotion")
    else:
        st.error("❌ Low chance of Promotion")

st.markdown("---")

# Table
st.subheader("📋 Data")
st.dataframe(filtered_df)