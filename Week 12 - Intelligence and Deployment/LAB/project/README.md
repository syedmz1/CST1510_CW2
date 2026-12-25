# CST1510_CW2 — COVID-19 Country Data App

An individual coursework project developed progressively across Weeks 8–12. It retrieves COVID-19 country statistics from the disease.sh API, cleans the response with pandas, stores the records and user accounts in SQLite, and provides a protected Streamlit dashboard with an optional AI assistant.

**Dataset:** COVID-19 country statistics from `https://disease.sh/v3/covid-19/countries`.

## Setup

Run these commands from the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 fetch_data.py
python3 load_data.py
```

Then launch the application:

```bash
streamlit run main.py
```

Open the local URL shown by Streamlit. Register an account on the home page, then log in. The first run has no default username or password.

## Optional AI assistant

The Ask AI page is optional. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`, replace the example value with your provider API key, and restart Streamlit. Never commit the real `secrets.toml` file. The app still works without an AI key; the page explains how to configure it.

## Project structure

```text
CST1510_CW2/
├── fetch_data.py             # Week 8: retrieve and clean API data
├── load_data.py              # Week 10: load CSV and migrate Week 9 users
├── main.py                   # Week 11: registration and login page
├── app_model/
│   ├── db.py                 # SQLite connection
│   ├── schema.py              # user table definition
│   ├── users.py               # bcrypt, user CRUD and migration
│   ├── records.py             # data loading, search and CRUD
│   ├── session.py             # Streamlit login session
│   └── ai.py                  # Week 12: AI helper
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── tests/test_project.py      # automated tests (no live API calls)
├── DATA/                      # generated data and local database
└── .streamlit/                # example only; real secrets stay private
```

## Tests

Run from the project root:

```bash
python3 -m pytest -q
```

Tests use temporary SQLite databases and a fake AI client, so they do not require the live dataset API or a real AI API key.

## Security and files excluded from Git

`.gitignore` excludes the local SQLite database, migrated user file, real Streamlit secrets, virtual environment, caches and practice files. `DATA/raw.csv` is generated from the API and is expected by the Week 8 lab to be committed as the project's dataset. Do not commit real API keys, passwords or personal account data.

## Development notes

The project was built in stages: Week 8 API/data cleaning; Week 9 bcrypt authentication; Week 10 SQLite and an `app_model` package (the old `auth.py` is retired after user migration); Week 11 Streamlit pages, session state and CRUD; Week 12 optional AI integration and automated tests. The Git history should show the actual commits made during development; do not invent earlier commits.
