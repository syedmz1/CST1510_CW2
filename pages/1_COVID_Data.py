"""Protected page: browse and filter COVID-19 country statistics."""
import streamlit as st
import pandas as pd
from app_model.session import require_login
from app_model.data_service import load_covid_data

st.set_page_config(page_title="Country Data", layout="wide")
require_login()
st.title("Country Data")
st.caption("Country-level statistics retrieved from the disease.sh COVID-19 API.")

@st.cache_data(ttl=3600)
def get_data(refresh=False):
    return load_covid_data(refresh=refresh)

refresh_clicked = st.button("Refresh data from API")
try:
    if refresh_clicked:
        get_data.clear()
        df = load_covid_data(refresh=True)
    else:
        df = get_data()
except Exception as error:
    st.error(f"The dataset could not be loaded: {error}")
    st.info("Check your internet connection, then run `python fetch_data.py` from the project folder.")
    st.stop()

search = st.text_input("Search for a country")
continents = sorted(df["continent"].dropna().astype(str).unique()) if "continent" in df else []
chosen = st.multiselect("Filter by continent", continents, default=continents)
filtered = df.copy()
if search:
    filtered = filtered[filtered["country"].astype(str).str.contains(search, case=False, na=False)]
if chosen:
    filtered = filtered[filtered["continent"].isin(chosen)]
columns = [c for c in ["country", "continent", "cases", "deaths", "recovered", "tests", "population", "active"] if c in filtered.columns]
st.write(f"Showing **{len(filtered)}** of **{len(df)}** countries/territories.")
st.dataframe(filtered[columns], use_container_width=True, hide_index=True)

st.download_button("Download filtered CSV", filtered[columns].to_csv(index=False), "covid_country_data.csv", "text/csv")
