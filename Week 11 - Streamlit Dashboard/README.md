# Week 11 - Streamlit Dashboard

This folder contains the Week 11 Streamlit lab and its self-contained project under `LAB/project/`. The notebook's 4 Python code cells were executed in the uploaded notebook and their saved outputs are preserved.

## Setup

Open `LAB/project/` in the VS Code terminal and install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

`DATA/raw.csv` is included. To refresh it, run `python3 fetch_data.py`. Create the local SQLite database before launching the app:

```bash
python3 load_data.py
```

Then run the two small Streamlit practice apps described in the notebook:

```bash
streamlit run practice/practice_app.py
streamlit run practice/practice_state.py
```

Finally run the actual application:

```bash
streamlit run main.py
```

Register a test account, log in, open the Data, Dashboard and Manage pages, and check the search, sort, charts, and CRUD actions. `DATA/app.db` is generated locally and is not included.

## Git and private files

The `.gitignore` excludes the local database, legacy user file, secrets, Python caches and the `practice/` folder as required by the lab. The notebook's saved outputs are preserved. The manual browser checks described in Markdown are separate from notebook cell execution; complete those in the running Streamlit app.
