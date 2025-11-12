import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np

df = pd.read_csv("E:\python codes\DMart_sample_data.csv")
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Month'] = df['Date'].dt.to_period('M').astype(str)
df['Sales'] = df['Total']
df['EstimatedCost'] = df['UnitPrice'] * 0.7
df['Profit'] = df['Sales'] - (df['Quantity'] * df['EstimatedCost'])

# KPIs
st.title("🛒 D-Mart Sales Dashboard")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${df['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"${df['Profit'].sum():,.0f}")
col3.metric("Unique Customers", f"{df['FullName'].nunique():,}")

# Charts
top_products = df.groupby('ProductCategory')['Sales'].sum().sort_values(ascending=False).reset_index()
fig1 = px.bar(top_products, x='ProductCategory', y='Sales', title="Top Product Categories")
st.plotly_chart(fig1)

monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()
fig2 = px.line(monthly_sales, x='Month', y='Sales', title="Monthly Sales Trend")
st.plotly_chart(fig2)

fig3 = px.pie(df, names='CustomerType', title="Sales by Customer Type")
st.plotly_chart(fig3)

fig4 = px.scatter(df, x='Quantity', y='Sales', color='ProductCategory', title="Outlier Detection (Sales vs Quantity)")
st.plotly_chart(fig4)
