import pandas as pd
import json
import streamlit as st
import plotly.express as px

st.title("Near Miss Dashboard")

# -------------------------------
# Load JSON file
# -------------------------------
with open("db.dashboard_incidents.json", "r") as f:
    data = json.load(f)

# Convert JSON to DataFrame
df = pd.json_normalize(data)

# Handle missing data
df.fillna("Unknown", inplace=True)

# -------------------------------
# Show raw data and columns
# -------------------------------
st.subheader("Raw Data")
st.dataframe(df)

st.subheader("Columns in Dataset")
st.write(df.columns)

# -------------------------------
# 1. Pie chart: Primary Category
# -------------------------------
if 'primary_category' in df.columns:
    st.subheader("Near Misses by Primary Category")
    pie_data = df['primary_category'].fillna("Unknown")
    pie_counts = pie_data.value_counts().reset_index()
    pie_counts.columns = ['Category', 'Count']
    fig1 = px.pie(pie_counts, names='Category', values='Count',
                  title='Distribution of Near Miss Categories')
    st.plotly_chart(fig1)
else:
    st.write("No 'primary_category' column found in data")

# -------------------------------
# 2. Bar chart: Severity Level
# -------------------------------
if 'severity_level' in df.columns:
    st.subheader("Near Misses by Severity Level")
    severity_data = df['severity_level'].fillna("Unknown")
    severity_counts = severity_data.value_counts().reset_index()
    severity_counts.columns = ['Severity Level', 'Count']
    fig2 = px.bar(severity_counts, x='Severity Level', y='Count',
                  title='Near Misses by Severity Level')
    st.plotly_chart(fig2)
else:
    st.write("No 'severity_level' column found in data")

# -------------------------------
# 3. Trend over time
# -------------------------------
if 'incident_date' in df.columns:
    st.subheader("Trend of Near Misses Over Time")
    df['incident_date_parsed'] = pd.to_datetime(df['incident_date'], errors='coerce')
    trend_data = df.groupby('incident_date_parsed').size().reset_index(name='Count')
    fig3 = px.line(trend_data, x='incident_date_parsed', y='Count',
                   title='Near Miss Trend Over Time')
    st.plotly_chart(fig3)
else:
    st.write("No 'incident_date' column found in data")

# -------------------------------
# 4. Near misses by month
# -------------------------------
if 'month' in df.columns:
    st.subheader("Near Misses by Month")
    month_counts = df['month'].value_counts().sort_index().reset_index()
    month_counts.columns = ['Month', 'Count']
    fig4 = px.bar(month_counts, x='Month', y='Count', title='Near Misses by Month')
    st.plotly_chart(fig4)
else:
    st.write("No 'month' column found in data")

# -------------------------------
# 5. Near misses by region
# -------------------------------
if 'region' in df.columns:
    st.subheader("Near Misses by Region")
    region_data = df['region'].fillna("Unknown")
    region_counts = region_data.value_counts().reset_index()
    region_counts.columns = ['Region', 'Count']
    fig5 = px.pie(region_counts, names='Region', values='Count', title='Near Misses by Region')
    st.plotly_chart(fig5)
else:
    st.write("No 'region' column found in data")
