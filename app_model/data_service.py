"""Data loading service for the country-level COVID-19 dataset."""
from pathlib import Path
import pandas as pd
from fetch_data import RAW_FILE, fetch_and_save, tidy_data
from app_model.db import connect_database
from app_model.schema import create_tables
from app_model.records import replace_country_data, get_country_data


def load_covid_data(refresh=False):
    """Load the CSV cache (or refresh it), then persist and read it through SQLite."""
    path = Path(RAW_FILE)
    if refresh or not path.exists():
        df = fetch_and_save(path)
    else:
        try:
            df = tidy_data(pd.read_csv(path))
        except (OSError, ValueError, pd.errors.ParserError):
            df = fetch_and_save(path)
    conn = connect_database()
    try:
        create_tables(conn)
        replace_country_data(conn, df)
        saved_rows = get_country_data(conn)
        return pd.DataFrame([dict(row) for row in saved_rows])[df.columns.tolist()]
    finally:
        conn.close()
