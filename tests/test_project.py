"""Automated tests; run with: python -m pytest -q"""
import pandas as pd
import pytest

from app_model.db import connect_database
from app_model.schema import create_tables
from app_model.users import get_user, login_user, register_user
from app_model.records import add_record, delete_record, get_all_records, get_record, update_record, replace_country_data, get_country_data
from app_model.models import CountryRecord
from app_model.ai import build_data_summary
from fetch_data import tidy_data


@pytest.fixture
def conn(tmp_path):
    connection = connect_database(tmp_path / "test.db")
    create_tables(connection)
    yield connection
    connection.close()


def test_register_and_login_success(conn):
    assert register_user(conn, "student1", "securepass123")[0] is True
    assert login_user(conn, "student1", "securepass123")[0] is True


def test_duplicate_username_is_rejected_case_insensitively(conn):
    assert register_user(conn, "student1", "securepass123")[0] is True
    assert register_user(conn, "STUDENT1", "securepass123")[0] is False


def test_short_password_is_rejected(conn):
    assert register_user(conn, "student1", "short")[0] is False


def test_wrong_password_is_rejected(conn):
    register_user(conn, "student1", "securepass123")
    assert login_user(conn, "student1", "wrongpass123")[0] is False


def test_plain_password_is_not_stored(conn):
    register_user(conn, "student1", "securepass123")
    user = get_user(conn, "student1")
    assert "securepass123" not in user["password_hash"]
    assert user["password_hash"].startswith("$2")


def test_user_can_create_and_read_note(conn):
    register_user(conn, "student1", "securepass123")
    user_id = get_user(conn, "student1")["id"]
    record_id = add_record(conn, user_id, "Pakistan", "Review reported cases", "High")
    saved = get_record(conn, user_id, record_id)
    assert saved["country"] == "Pakistan"
    assert saved["priority"] == "High"


def test_user_can_update_note(conn):
    register_user(conn, "student1", "securepass123")
    user_id = get_user(conn, "student1")["id"]
    record_id = add_record(conn, user_id, "Pakistan", "Old note", "Low")
    assert update_record(conn, user_id, record_id, "India", "Updated note", "Normal") is True
    assert get_record(conn, user_id, record_id)["note"] == "Updated note"


def test_user_can_delete_note(conn):
    register_user(conn, "student1", "securepass123")
    user_id = get_user(conn, "student1")["id"]
    record_id = add_record(conn, user_id, "Pakistan", "Delete me", "Low")
    assert delete_record(conn, user_id, record_id) is True
    assert get_record(conn, user_id, record_id) is None


def test_users_cannot_read_each_others_notes(conn):
    register_user(conn, "student1", "securepass123")
    register_user(conn, "student2", "securepass123")
    first_id = get_user(conn, "student1")["id"]
    second_id = get_user(conn, "student2")["id"]
    record_id = add_record(conn, first_id, "Pakistan", "Private note", "Normal")
    assert get_record(conn, second_id, record_id) is None
    assert get_all_records(conn, second_id) == []


def test_country_record_object_calculates_fatality_rate():
    record = CountryRecord.from_mapping({"country": "Testland", "continent": "Asia", "cases": 200, "deaths": 4})
    assert record.country == "Testland"
    assert record.fatality_rate == pytest.approx(2.0)


def test_country_record_zero_cases_does_not_divide_by_zero():
    record = CountryRecord.from_mapping({"country": "Testland", "cases": 0, "deaths": 0})
    assert record.fatality_rate == 0.0


def test_tidy_data_removes_rows_missing_required_values():
    raw = pd.DataFrame({
        "country": ["A", None, "C"],
        "continent": ["Asia", "Europe", "Africa"],
        "cases": [10, 20, None],
        "deaths": [1, 2, 3],
        "unused": ["x", "y", "z"],
    })
    clean = tidy_data(raw)
    assert clean["country"].tolist() == ["A"]
    assert "unused" not in clean.columns


def test_ai_summary_uses_dataframe_totals():
    df = pd.DataFrame({"country": ["A", "B"], "continent": ["Asia", "Europe"], "cases": [10, 20], "deaths": [1, 2]})
    summary = build_data_summary(df)
    assert "Total cases: 30" in summary
    assert "Rows: 2" in summary


def test_country_dataset_is_saved_to_and_read_from_sqlite(conn):
    frame = pd.DataFrame({
        "country": ["A", "B"], "continent": ["Asia", "Europe"],
        "cases": [100, 200], "deaths": [1, 2],
        "recovered": [90, 180], "tests": [500, 800],
        "population": [1000, 2000], "active": [9, 18],
    })
    assert replace_country_data(conn, frame) == 2
    stored = get_country_data(conn)
    assert len(stored) == 2
    assert stored[0]["country"] == "B"
    assert stored[0]["cases"] == 200
