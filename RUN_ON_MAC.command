#!/bin/bash
cd "$(dirname "$0")"
echo "Setting up CST1510 Coursework 2..."
if [ ! -d ".venv" ]; then
  python3 -m venv .venv || { echo "Could not create a virtual environment. Install Python 3 first."; read -r; exit 1; }
fi
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python fetch_data.py || echo "Data download did not complete. The app will still open; check the API connection from the Country Data page."
streamlit run main.py
