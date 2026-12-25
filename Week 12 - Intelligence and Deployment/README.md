# Week 12 - Intelligence and Deployment

This folder contains the Week 12 AI, testing and deployment lab, with a self-contained project under `LAB/project/`. The notebook's 7 Python code cells were executed in the uploaded notebook and their outputs are preserved.

## Setup

Open `LAB/project/` in the VS Code terminal and install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

`DATA/raw.csv` is included. To refresh it, run `python3 fetch_data.py`. Create the local database before running notebook cells that query it or launching Streamlit:

```bash
python3 load_data.py
```

Run the application with:

```bash
streamlit run main.py
```

## AI key

A real API key is optional. The uploaded notebook correctly skips the live API call when no key is supplied. `.streamlit/secrets.toml.example` is included as a template; the real `.streamlit/secrets.toml` is not included and must never be committed. If you later use a key, copy the example to `secrets.toml`, add the key locally, and keep that file private.

## Automated tests

The project includes 13 pytest test functions in `LAB/project/tests/test_project.py`. The tests do not require a real AI key or a live AI request. Run them from `LAB/project/`:

```bash
python3 -m pytest -q
```

The uploaded notebook has executed its data-summary and no-key paths. The pytest command is a separate terminal step and should be run on your Mac before committing.

## Git and private files

The `.gitignore` excludes `DATA/app.db`, `DATA/users.txt`, `.streamlit/secrets.toml`, Python caches, and practice files. The archive contains only `secrets.toml.example`, not a real secrets file. The notebook's `git check-ignore` cell should be rerun after placing this folder inside your existing Git repository.
