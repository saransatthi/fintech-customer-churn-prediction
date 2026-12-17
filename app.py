import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px
from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# MySQL Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=st.secrets["mysql"]["password"],
    database="fintech_churn_db"
)

st.success("MySQL Database Connected Successfully!")

# Page configuration
st.set_page_config(
    page_title="FinTech Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load customer risk report
df = pd.read_sql("SELECT * FROM customer_risk_report", conn)

if st.button("Refresh Data"):
    df = pd.read_sql("SELECT * FROM customer_risk_report", conn)
    st.success("Data Refreshed Successfully!")

# Dashboard title
st.title("FinTech Customer Churn Prediction")
st.subheader("Customer Risk Analysis Dashboard")

# KPI Metrics
total_customers = len(df)
high_risk = (df["Risk_Category"] == "High Risk").sum()
medium_risk = (df["Risk_Category"] == "Medium Risk").sum()
low_risk = (df["Risk_Category"] == "Low Risk").sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("High Risk", high_risk)
col3.metric("Medium Risk", medium_risk)
col4.metric("Low Risk", low_risk)

# Risk distribution
st.subheader("Customer Risk Distribution")

risk_counts = df["Risk_Category"].value_counts().reset_index()
risk_counts.columns = ["Risk Category", "Customer Count"]

fig = px.bar(
    risk_counts,
    x="Risk Category",
    y="Customer Count",
    color="Risk Category",
    title="Customers by Risk Category"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Churn Probability Distribution")

fig2 = px.histogram(
    df,
    x="Churn_Probability",
    nbins=20,
    title="Customer Churn Probability"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Confusion Matrix")

cm = confusion_matrix(
    df["Actual_Churn"],
    df["Predicted_Churn"]
)

fig3 = px.imshow(
    cm,
    text_auto=True,
    labels=dict(x="Predicted", y="Actual", color="Count"),
    x=["No Churn", "Churn"],
    y=["No Churn", "Churn"],
    title="Confusion Matrix"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Model Performance Metrics")

accuracy = accuracy_score(df["Actual_Churn"], df["Predicted_Churn"])
precision = precision_score(df["Actual_Churn"], df["Predicted_Churn"])
recall = recall_score(df["Actual_Churn"], df["Predicted_Churn"])
f1 = f1_score(df["Actual_Churn"], df["Predicted_Churn"])

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", f"{accuracy:.2%}")
col2.metric("Precision", f"{precision:.2%}")
col3.metric("Recall", f"{recall:.2%}")
col4.metric("F1 Score", f"{f1:.2%}")

# Filter customers
st.subheader("Customer Risk Details")

selected_risk = st.selectbox(
    "Select Risk Category",
    ["All", "High Risk", "Medium Risk", "Low Risk"]
)

if selected_risk == "All":
    filtered_df = df
else:
    filtered_df = df[df["Risk_Category"] == selected_risk]

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Risk Report",
    data=csv,
    file_name="fintech_customer_risk_report.csv",
    mime="text/csv"
)

st.dataframe(filtered_df, use_container_width=True)