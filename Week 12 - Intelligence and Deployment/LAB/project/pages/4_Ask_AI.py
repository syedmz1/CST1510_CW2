"""
pages/4_Ask_AI.py - Week 12: chat with an AI about the COVID-19 data.
"""

import os
import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()


def find_api_key():
    """Find the key in an environment variable or Streamlit secrets."""
    key = os.environ.get("AI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:
        return None


st.title("Ask AI about the COVID-19 data")
st.caption(f"Provider: {AI_PROVIDER}")
api_key = find_api_key()
if not api_key:
    st.info(
        "The AI feature is optional and needs an API key. Create `.streamlit/secrets.toml` "
        "from `.streamlit/secrets.toml.example`, add your key, and restart the app. "
        "Never upload the real secrets file to GitHub."
    )
    st.stop()

conn = connect_database()
try:
    df = get_all_records(conn)
finally:
    conn.close()

if df.empty:
    st.info("The database is empty. Run `python3 load_data.py` first.")
    st.stop()

if "chat" not in st.session_state:
    st.session_state["chat"] = []

for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question about the dataset")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.spinner("Thinking..."):
        answer = ask_ai(question, df, api_key, st.session_state["chat"])
    with st.chat_message("assistant"):
        st.write(answer)
    st.session_state["chat"].extend([
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ])

if st.session_state["chat"] and st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()
