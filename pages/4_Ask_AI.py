"""Optional protected AI assistant for questions about the country dataset."""
import os
import streamlit as st
from app_model.ai import ask_ai
from app_model.data_service import load_covid_data
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()
st.title("Ask AI About the Dataset")
st.caption("Optional feature. The AI receives a compact dataset summary, not the full country table.")
try:
    api_key = os.environ.get("AI_API_KEY") or st.secrets.get("AI_API_KEY", "")
except Exception:
    api_key = os.environ.get("AI_API_KEY", "")
try:
    base_url = os.environ.get("AI_BASE_URL") or st.secrets.get("AI_BASE_URL", "")
    model = os.environ.get("AI_MODEL") or st.secrets.get("AI_MODEL", "gpt-4o-mini")
except Exception:
    base_url, model = "", "gpt-4o-mini"

if not api_key:
    st.info("AI is optional. To enable it, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your own API key. Do not commit the real key.")
else:
    try:
        df = load_covid_data()
        if "chat_history" not in st.session_state:
            st.session_state["chat_history"] = []
        for message in st.session_state["chat_history"]:
            with st.chat_message(message["role"]):
                st.write(message["content"])
        question = st.chat_input("Ask about the country data")
        if question:
            st.session_state["chat_history"].append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.write(question)
            answer = ask_ai(question, df, api_key, st.session_state["chat_history"][:-1], base_url, model)
            st.session_state["chat_history"].append({"role": "assistant", "content": answer})
            with st.chat_message("assistant"):
                st.write(answer)
    except Exception as error:
        st.error(f"Could not load data for the AI assistant: {error}")
