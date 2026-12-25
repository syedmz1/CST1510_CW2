"""
pages/1_Data.py - Week 11: inspect, search, sort and filter COVID-19 records.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()
st.title("COVID-19 country data")

conn = connect_database()
try:
    try:
        df = get_all_records(conn)
        total_rows = count_records(conn)
        columns = get_columns(conn)
    except Exception:
        st.info("The database has no records yet. Run `python3 fetch_data.py`, then `python3 load_data.py`.")
        st.stop()

    if df.empty:
        st.info("The records table is empty. Run `python3 load_data.py` after fetching the CSV.")
        st.stop()

    left, right = st.columns([1, 2])
    search_column = left.selectbox("Search in column", columns)
    search_text = right.text_input("Contains")
    if search_text:
        df = search_records(conn, search_column, search_text)

    # Dataset-aware exercise: allow a numeric range filter instead of assuming a 'mag' column.
    number_columns = [c for c in df.select_dtypes(include="number").columns if c != "row_id"]
    if number_columns and not df.empty:
        filter_column = st.selectbox("Optional numeric filter", ["None"] + number_columns)
        if filter_column != "None":
            numeric_values = df[filter_column].dropna()
            if not numeric_values.empty:
                minimum = float(numeric_values.min())
                maximum = float(numeric_values.max())
                if minimum < maximum:
                    step = max((maximum - minimum) / 100, 0.01)
                    selected_range = st.slider(
                        f"{filter_column} range", min_value=minimum, max_value=maximum,
                        value=(minimum, maximum), step=step,
                    )
                    df = df[df[filter_column].between(*selected_range)]

    if not df.empty:
        sort_column = st.selectbox("Sort by", list(df.columns))
        largest_first = st.checkbox("Largest first", value=True)
        df = df.sort_values(sort_column, ascending=not largest_first)
    st.caption(f"Showing {len(df)} of {total_rows} rows")
    st.dataframe(df, hide_index=True, use_container_width=True)
finally:
    conn.close()
