# Week 10 - SQL, Properly

This folder contains the Week 10 SQL and SQLite lab. The notebooks and supporting project files are kept together under `LAB/`.

## Notebooks

- `LAB/W10_SQL_Basics.ipynb` is a Markdown-based SQL lesson. It intentionally has no executable Python cells. Follow its instructions and run the SQL blocks in DB Browser for SQLite or SQLiteOnline.
- `LAB/W10_Lab.ipynb` is the Python/SQLite lab. Its 9 code cells were executed in the uploaded notebook and the saved outputs are preserved.

## Setup and run

Open `LAB/project/` in the VS Code terminal and install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

The dataset snapshot `DATA/raw.csv` is included. To refresh it from the Week 8 API, run:

```bash
python3 fetch_data.py
```

The notebook's Step 6 uses `load_data.py` to create the local SQLite database and tables:

```bash
python3 load_data.py
```

`DATA/app.db` is deliberately omitted from this package because it is generated locally, may contain account hashes, and is excluded by `.gitignore`. Run `load_data.py` before the notebook cells that inspect the real database.

## Week 9 migration note

`auth.py` is retained in this Week 10 folder because the initial migration/check step refers to the old Week 9 authentication file. `app_model/users.py` is the replacement used by the database-backed application. No `DATA/users.txt` file was included in the upload, and the saved Week 10 database output shows an empty users table, so there were no legacy accounts in this package to migrate. If you have a Week 9 `users.txt` in your original repository, copy it into this week's `LAB/project/DATA/` before running `load_data.py`.

## Git and private files

The `.gitignore` in `LAB/project/` excludes `DATA/app.db`, `DATA/users.txt`, `.streamlit/secrets.toml`, Python caches, and practice files. The uploaded archive is not itself a Git repository, so the notebook's `git check-ignore` cell should be rerun after this folder is placed inside your existing `CST1510_CW2` Git repository.
