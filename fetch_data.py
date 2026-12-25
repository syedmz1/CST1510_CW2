"""Fetch country-level COVID-19 statistics from disease.sh and save DATA/raw.csv.

Run from the project folder: python fetch_data.py
"""
from pathlib import Path
import requests
import pandas as pd

API_URL = "https://disease.sh/v3/covid-19/countries"
PROJECT_DIR = Path(__file__).resolve().parent
RAW_FILE = PROJECT_DIR / "DATA" / "raw.csv"
KEEP_COLUMNS = ["country", "continent", "cases", "deaths", "recovered", "tests", "population", "active"]
REQUIRED_COLUMNS = ["country", "continent", "cases"]


def get_data(url=API_URL, params=None):
    """Request JSON data; return None when the network request fails."""
    try:
        response = requests.get(url, params=params or {}, timeout=20)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Could not retrieve the dataset: {error}")
        return None


def make_table(data, records_key=None):
    """Convert a JSON list or a list nested in a dictionary into a DataFrame."""
    if data is None:
        raise ValueError("No API data was supplied.")
    records = data[records_key] if records_key else data
    if not isinstance(records, list):
        raise ValueError("The API response did not contain a list of country records.")
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Keep required columns, remove rows without key fields and normalise numbers."""
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")
    available = [column for column in KEEP_COLUMNS if column in df.columns]
    clean = df.loc[:, available].copy()
    clean = clean.dropna(subset=REQUIRED_COLUMNS)
    clean["country"] = clean["country"].astype(str).str.strip()
    clean["continent"] = clean["continent"].fillna("Unknown").astype(str)
    for column in ["cases", "deaths", "recovered", "tests", "population", "active"]:
        if column in clean.columns:
            clean[column] = pd.to_numeric(clean[column], errors="coerce").fillna(0)
    clean = clean[clean["country"] != ""]
    return clean.reset_index(drop=True)


def save_data(df, path=RAW_FILE):
    """Create the destination directory and write the cleaned table as CSV."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path


def fetch_and_save(path=RAW_FILE):
    """Fetch, clean and save the dataset; return the cleaned DataFrame."""
    data = get_data()
    if data is None:
        raise RuntimeError("The COVID-19 API could not be reached. Check your internet connection and try again.")
    clean = tidy_data(make_table(data))
    if clean.empty:
        raise RuntimeError("The API returned no usable country records.")
    save_data(clean, path)
    return clean


if __name__ == "__main__":
    try:
        df = fetch_and_save()
        print(f"Saved {len(df)} country records to {RAW_FILE}")
        print(df.head().to_string(index=False))
    except (RuntimeError, ValueError) as error:
        raise SystemExit(str(error))
