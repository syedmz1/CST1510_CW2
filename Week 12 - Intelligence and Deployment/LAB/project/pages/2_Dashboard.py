"""
pages/2_Dashboard.py - Week 11: dashboard for the COVID-19 country dataset.

Question: which continent has the highest average number of COVID-19 cases per country?
The controls let the user change the grouping and measure columns.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()
st.title("COVID-19 dashboard")

conn = connect_database()
try:
    df = get_all_records(conn)
finally:
    conn.close()

if df.empty:
    st.info("The database is empty. Run `python3 load_data.py` first.")
    st.stop()

text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes(include="number").columns if c != "row_id"]
if not text_columns or not number_columns:
    st.warning("The dataset needs at least one text column and one numeric column for this dashboard.")
    st.stop()

category = st.sidebar.selectbox("Group by (text column)", text_columns, index=(text_columns.index("continent") if "continent" in text_columns else 0))
default_measure = "cases" if "cases" in number_columns else number_columns[0]
value = st.sidebar.selectbox("Measure (number column)", number_columns, index=number_columns.index(default_measure))

choices = sorted(df[category].dropna().unique().tolist())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
filtered = df[df[category].isin(chosen)].dropna(subset=[value])
if filtered.empty:
    st.warning("No rows match these filters.")
    st.stop()

averages = filtered.groupby(category)[value].mean().sort_values(ascending=False)
top_group = str(averages.index[0])

c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(filtered))
c2.metric(f"Average {value}", round(float(filtered[value].mean()), 2))
c3.metric(f"Highest average {value}", top_group)

left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(filtered[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(averages)

st.subheader(f"Distribution of {value}")
st.line_chart(filtered[value].reset_index(drop=True))
