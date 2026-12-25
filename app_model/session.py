"""Streamlit login-session helpers."""
import streamlit as st


def init_session():
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "user_id" not in st.session_state:
        st.session_state["user_id"] = None
    if "username" not in st.session_state:
        st.session_state["username"] = None


def log_in(user_id, username):
    st.session_state["logged_in"] = True
    st.session_state["user_id"] = int(user_id)
    st.session_state["username"] = username


def log_out():
    st.session_state["logged_in"] = False
    st.session_state["user_id"] = None
    st.session_state["username"] = None


def require_login():
    init_session()
    if not st.session_state["logged_in"]:
        st.warning("Please log in from the home page to access this page.")
        st.stop()
