#!/bin/bash
cd "$(dirname "$0")"
if [ ! -d ".venv" ]; then
  python3 -m venv .venv || { echo "Could not create a virtual environment."; read -r; exit 1; }
fi
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
printf "\nPress Return to close this window."
read -r
