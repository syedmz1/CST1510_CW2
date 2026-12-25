"""Week 12 tests. Run from the project root with: python3 -m pytest -q"""

import pandas as pd

from app_model.ai import ask_ai, build_data_summary
from app_model.db import connect_database
from app_model.records import (
    add_record, count_records, delete_record, get_all_records,
    search_records, update_record,
)
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user


def make_db(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def make_records(tmp_path):
    conn = make_db(tmp_path)
    pd.DataFrame({"name": ["alpha", "beta"], "score": [1.0, 2.0], "kind": ["cat", "dog"]}).to_sql(
        "records", conn, index=False
    )
    return conn


def test_register_then_login(tmp_path):
    conn = make_db(tmp_path)
    try:
        assert register_user(conn, "anna", "longenough1")[0] is True
        assert login_user(conn, "anna", "longenough1")[0] is True
    finally:
        conn.close()


def test_wrong_password_is_refused(tmp_path):
    conn = make_db(tmp_path)
    try:
        register_user(conn, "anna", "longenough1")
        assert login_user(conn, "anna", "not-the-password")[0] is False
    finally:
        conn.close()


def test_duplicate_username_is_refused_case_insensitively(tmp_path):
    conn = make_db(tmp_path)
    try:
        register_user(conn, "anna", "longenough1")
        assert register_user(conn, "ANNA", "longenough1")[0] is False
    finally:
        conn.close()


def test_short_password_is_refused(tmp_path):
    conn = make_db(tmp_path)
    try:
        assert register_user(conn, "anna", "short")[0] is False
    finally:
        conn.close()


def test_password_is_not_stored_as_plain_text(tmp_path):
    conn = make_db(tmp_path)
    try:
        register_user(conn, "anna", "longenough1")
        assert "longenough1" not in get_user(conn, "anna")[2]
    finally:
        conn.close()


def test_add_update_delete(tmp_path):
    conn = make_records(tmp_path)
    try:
        add_record(conn, {"name": "gamma", "score": 3.0, "kind": "bird"})
        assert count_records(conn) == 3
        row_id = int(get_all_records(conn).iloc[-1]["row_id"])
        assert update_record(conn, row_id, "score", 9.0) == 1
        assert get_all_records(conn).iloc[-1]["score"] == 9.0
        assert delete_record(conn, row_id) == 1
        assert count_records(conn) == 2
    finally:
        conn.close()


def test_search_finds_a_known_row(tmp_path):
    conn = make_records(tmp_path)
    try:
        assert len(search_records(conn, "name", "alpha")) == 1
    finally:
        conn.close()


def test_unknown_column_is_blocked(tmp_path):
    conn = make_records(tmp_path)
    try:
        try:
            search_records(conn, "score; DROP TABLE records", "x")
        except ValueError:
            pass
        else:
            raise AssertionError("Unknown column should have been rejected")
    finally:
        conn.close()


def test_delete_missing_row_returns_zero(tmp_path):
    conn = make_records(tmp_path)
    try:
        assert delete_record(conn, 9999) == 0
    finally:
        conn.close()


def test_summary_mentions_row_count_and_columns():
    summary = build_data_summary(pd.DataFrame({"x": [1, 2, 3]}))
    assert "3 rows" in summary
    assert "x" in summary


def test_summary_counts_categories():
    summary = build_data_summary(pd.DataFrame({"kind": ["cat", "cat", "dog"]}))
    assert "cat: 2" in summary
    assert "dog: 1" in summary


class FakeClient:
    """A local stand-in for the API; tests do not call a real service."""

    def __init__(self):
        self.sent = None
        self.chat = self
        self.completions = self

    def create(self, **kwargs):
        self.sent = kwargs["messages"]
        message = type("Message", (), {"content": "fake answer"})()
        choice = type("Choice", (), {"message": message})()
        return type("Response", (), {"choices": [choice]})()


def test_ask_ai_sends_question_and_returns_answer():
    client = FakeClient()
    answer = ask_ai("How many rows?", pd.DataFrame({"x": [1, 2]}), client=client)
    assert answer == "fake answer"
    assert client.sent[-1] == {"role": "user", "content": "How many rows?"}


def test_ask_ai_without_key_returns_instructions():
    answer = ask_ai("hi", pd.DataFrame({"x": [1]}))
    assert "No API key" in answer
