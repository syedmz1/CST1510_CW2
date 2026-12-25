DATA folder for this weekly project.
raw.csv is included as the Week 8 COVID-19 dataset snapshot. To refresh it, run:
  python3 fetch_data.py

app.db is intentionally not included. It is generated locally by running:
  python3 load_data.py
The SQLite database is local/private and excluded by .gitignore.
A legacy Week 9 DATA/users.txt file is not included; if you have one in your original
Week 9 project and need to migrate it, copy it here temporarily before running load_data.py.
