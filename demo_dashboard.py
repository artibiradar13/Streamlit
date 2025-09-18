# demo_dashboard.py

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Sidebar ---
st.sidebar.title("Dashboard Controls")
selected_year = st.sidebar.multiselect("Select Year", [2022, 2023, 2024, 2025])
show_chart = st.sidebar.checkbox("Show Sales Chart", value=True)

#--dummy data--
np.random.seed(42)
months = pd.date_range(start="2022-01-01", periods=48, freq="M").strftime("%b")
sales = np.random.randint(1000, 5000, size=48)
df = pd.DataFrame({"Month": months, "Sales": sales})

col1,col2 =st.columns(2)
#----KPI---
st.title("Sales dashboard")
if selected_year:
    filter_year=df[df["Month.year"]==selected_year]
    filtered_total_sales =filter_year["Sales"].sum()
    filtered_avg_sales =filter_year["Sales"].mean()
    col1.metric("Total sales",filtered_total_sales)
    col2.metric("Average sales",filtered_avg_sales)
else:
    total_sales =df["Sales"].sum()
    avg_sales =df["Sales"].mean()

col1.metric("Total sales",total_sales)
col2.metric("Average sales",avg_sales)


#chart
if show_chart:
    st.line_chart(data=df,x="Month",y="Sales")
