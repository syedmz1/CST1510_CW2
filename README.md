# CST1510 Coursework 2 — COVID-19 Country Explorer

A Streamlit application built around the country-level COVID-19 data API used in the Week 8 project. It combines external data retrieval, data cleaning, a `CountryRecord` class, bcrypt authentication, SQLite storage for country statistics and user records, protected Streamlit pages, summary charts and user-specific CRUD research notes. The optional AI page requires a separately configured API key.

## Requirements

- Python 3.10 or newer
- Internet connection for the disease.sh API and optional AI feature

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\\Scripts\\activate     # Windows
python -m pip install -r requirements.txt
```

## Get the data and run

```bash
python fetch_data.py
streamlit run main.py
```

The data script requests `https://disease.sh/v3/covid-19/countries`, keeps the selected country-level columns, removes rows missing required fields and saves `DATA/raw.csv`. The app loads the local CSV, writes the country statistics to SQLite, then reads the saved records for the pages. Use **Refresh data from API** on the Country Data page to retrieve a newer response. If there is no CSV and the API is unavailable, the app displays an error rather than inventing records. The endpoint is described in the [disease.sh API repository](https://github.com/disease-sh/API) and its [API documentation](https://disease.sh/docs/).

## Application pages

- **Home:** register, log in and log out.
- **COVID Data:** search and filter countries, inspect the cleaned table and download a filtered CSV.
- **Dashboard:** view reported totals and continent/country charts.
- **Manage Notes:** create, read, update and delete private country research notes.
- **SQLite:** stores the loaded country data, user accounts and private research notes.
- **Ask AI:** optional OpenAI-compatible chat using a compact summary of the dataset. The rest of the app works without an AI key.

## Project structure

```text
CST1510_CW2/
├── main.py
├── fetch_data.py
├── requirements.txt
├── README.md
├── .gitignore
├── app_model/
│   ├── db.py
│   ├── schema.py
│   ├── users.py
│   ├── session.py
│   ├── records.py
│   ├── models.py
│   ├── data_service.py
│   └── ai.py
├── pages/
│   ├── 1_COVID_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── tests/test_project.py
├── DATA/
└── .streamlit/secrets.toml.example
```

## Tests

```bash
python -m pytest -q
```

The tests use temporary SQLite databases and in-memory DataFrames. They do not require a live API call or an AI API key. They check registration, login, password hashing, validation, CRUD operations, user-level note access, the country object, data cleaning and AI summary generation.

## Security and configuration

Passwords are hashed with bcrypt and checked with `bcrypt.checkpw`; plain passwords are not saved. SQL statements use `?` placeholders. Update and delete statements include both the record ID and logged-in user ID. SQLite foreign keys are enabled. The real `.streamlit/secrets.toml`, `.env`, database and local virtual environment are excluded by `.gitignore`.

To enable the optional AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add an API key. Never commit the real key. Provider base URL and model can also be set in secrets, for a compatible provider.

## Notes

The API supplies reported historical totals and may change availability, fields or values. The dashboard sums the latest dataset response; it should not be interpreted as a real-time epidemiological measure. If the provider is unavailable, use an existing `DATA/raw.csv` cache or retry later.
