"""Protected page: summary metrics and visualisations."""
import streamlit as st
from app_model.session import require_login
from app_model.data_service import load_covid_data
from app_model.models import CountryRecord

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()
st.title("COVID-19 Dashboard")
st.caption("Aggregated values from the currently loaded country dataset. These are reported totals, not a live infection rate.")

@st.cache_data(ttl=3600)
def get_data():
    return load_covid_data()

try:
    df = get_data()
except Exception as error:
    st.error(f"The dataset could not be loaded: {error}")
    st.stop()

cases = int(df["cases"].sum()) if "cases" in df else 0
deaths = int(df["deaths"].sum()) if "deaths" in df else 0
recovered = int(df["recovered"].sum()) if "recovered" in df else 0
c1, c2, c3, c4 = st.columns(4)
c1.metric("Countries / territories", f"{len(df):,}")
c2.metric("Reported cases", f"{cases:,}")
c3.metric("Reported deaths", f"{deaths:,}")
c4.metric("Reported recoveries", f"{recovered:,}")

if "continent" in df and "cases" in df:
    grouped = df.groupby("continent", dropna=False)["cases"].sum().sort_values(ascending=False)
    st.subheader("Reported cases by continent")
    st.bar_chart(grouped)
if "country" in df and "cases" in df:
    top = df.nlargest(10, "cases").set_index("country")["cases"]
    st.subheader("Ten countries with the highest reported case totals")
    st.bar_chart(top)

if not df.empty:
    example = CountryRecord.from_mapping(df.iloc[0].to_dict())
    st.subheader("Example country object")
    st.write(f"The `CountryRecord` class represents a row as an object. Example: **{example.country}** has a calculated reported fatality ratio of **{example.fatality_rate:.2f}%** (deaths divided by cases).")
