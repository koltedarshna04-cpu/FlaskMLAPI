import pandas as pd
import streamlit as st
import plotly.express as px

# Load your cleaned dataset from Downloads
df = pd.read_csv("C:/Users/lenovo/Downloads/clean_amazon_orders.csv", parse_dates=["Date"])

# Create a monthly column
df['OrderMonth'] = df['Date'].dt.to_period('M').dt.to_timestamp()

# KPIs
st.metric("Total Sales", f"${df['Amount'].sum():,.2f}")
st.metric("Avg Order Value", f"${df['Amount'].mean():,.2f}")
st.metric("Orders Count", df['Order ID'].nunique())

# Monthly trend chart
monthly = df.groupby('OrderMonth')['Amount'].sum().reset_index()
st.plotly_chart(px.line(monthly, x='OrderMonth', y='Amount', title='Monthly Revenue Trend'))
