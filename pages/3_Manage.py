"""Protected CRUD page for user-owned research notes."""
import pandas as pd
import streamlit as st
from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_record, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage Notes", layout="wide")
require_login()
user_id = st.session_state["user_id"]
st.title("Manage Research Notes")
st.caption("Create, view, update and delete private notes associated with a country.")
conn = connect_database()

with st.expander("Create a note", expanded=True):
    with st.form("create_note"):
        country = st.text_input("Country")
        note = st.text_area("Research note")
        priority = st.selectbox("Priority", ["Low", "Normal", "High"])
        submitted = st.form_submit_button("Save note")
    if submitted:
        if not country.strip() or not note.strip():
            st.error("Enter both a country and a note.")
        else:
            add_record(conn, user_id, country, note, priority)
            st.success("Note saved.")
            st.rerun()

rows = get_all_records(conn, user_id)
st.subheader("Your saved notes")
if rows:
    st.dataframe(pd.DataFrame([dict(row) for row in rows]), use_container_width=True, hide_index=True)
    ids = [row["id"] for row in rows]
    selected_id = st.selectbox("Choose a note to edit or delete", ids, format_func=lambda value: f"#{value} — {next(r['country'] for r in rows if r['id'] == value)}")
    selected = get_record(conn, user_id, selected_id)
    with st.form("edit_note"):
        edit_country = st.text_input("Country", value=selected["country"])
        edit_note = st.text_area("Research note", value=selected["note"])
        edit_priority = st.selectbox("Priority", ["Low", "Normal", "High"], index=["Low", "Normal", "High"].index(selected["priority"]))
        save = st.form_submit_button("Update note")
    if save:
        if not edit_country.strip() or not edit_note.strip():
            st.error("Country and note cannot be empty.")
        elif update_record(conn, user_id, selected_id, edit_country, edit_note, edit_priority):
            st.success("Note updated.")
            st.rerun()
    if st.button("Delete selected note", type="secondary"):
        if delete_record(conn, user_id, selected_id):
            st.success("Note deleted.")
            st.rerun()
else:
    st.info("You have not saved any notes yet.")
conn.close()
