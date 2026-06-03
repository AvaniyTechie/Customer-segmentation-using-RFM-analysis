import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    layout="wide"
)

# Load data
rfm = pd.read_excel("outputs/rfm_segments.xlsx")

# Title
st.title("📊 Customer Segmentation using RFM Analysis")

st.markdown("---")

# Sidebar
st.sidebar.header("Filter Customers")

segment = st.sidebar.selectbox(
    "Select Segment",
    rfm['Segment'].unique()
)

filtered = rfm[rfm['Segment'] == segment]

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    filtered.shape[0]
)

col2.metric(
    "Avg Recency",
    round(filtered['Recency'].mean(), 2)
)

col3.metric(
    "Avg Frequency",
    round(filtered['Frequency'].mean(), 2)
)

col4.metric(
    "Avg Monetary",
    round(filtered['Monetary'].mean(), 2)
)

st.markdown("---")

# Customer table
st.subheader(f"📋 {segment} Customers")

st.dataframe(filtered)

# Segment Distribution Chart
st.subheader("📈 Segment Distribution")

segment_counts = rfm['Segment'].value_counts().reset_index()

segment_counts.columns = ['Segment', 'Count']

fig = px.bar(
    segment_counts,
    x='Segment',
    y='Count',
    color='Segment'
)

st.plotly_chart(fig, use_container_width=True)

# Revenue Contribution
st.subheader("💰 Revenue Contribution")

revenue = rfm.groupby('Segment')['Monetary'].sum().reset_index()

fig2 = px.pie(
    revenue,
    names='Segment',
    values='Monetary'
)

st.plotly_chart(fig2, use_container_width=True)

