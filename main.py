"""Home page for the CST1510 COVID-19 country data application."""
import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_tables
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="COVID-19 Country Explorer", page_icon="🌍", layout="wide")
init_session()

conn = connect_database()
create_tables(conn)

st.title("COVID-19 Country Explorer")
st.write("Explore country-level COVID-19 statistics, view summary charts and keep private research notes.")

if st.session_state["logged_in"]:
    st.success(f"Logged in as **{st.session_state['username']}**.")
    st.info("Use the pages in the sidebar to explore the data, view the dashboard, manage notes and ask the optional AI assistant.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])
    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user["id"], user["username"])
                st.rerun()
            else:
                st.error(message)
    with register_tab:
        with st.form("register_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (at least 8 characters)", type="password")
            confirmation = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirmation:
                st.error("The passwords do not match.")
            else:
                ok, message = register_user(conn, new_username, new_password)
                (st.success if ok else st.error)(message)

conn.close()
