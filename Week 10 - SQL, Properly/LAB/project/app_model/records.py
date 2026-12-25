"""
records.py - Week 10: store and manage the API data in the records table.
"""

import pandas as pd

TABLE = "records"  # Fixed by the application, never supplied by a user.


def load_csv(conn, csv_path):
    """Load a CSV into SQLite and return the number of rows loaded."""
    df = pd.read_csv(csv_path)
    df.to_sql(TABLE, conn, if_exists="replace", index=False)
    return len(df)


def get_columns(conn):
    """Return the column names from the records table."""
    cur = conn.cursor()
    cur.execute(f'SELECT * FROM "{TABLE}" LIMIT 0')
    return [column[0] for column in cur.description]


def get_all_records(conn):
    """Return all records as a DataFrame, including SQLite's row id."""
    return pd.read_sql_query(f'SELECT rowid AS row_id, * FROM "{TABLE}"', conn)


def count_records(conn):
    """Return the number of records."""
    cur = conn.cursor()
    cur.execute(f'SELECT COUNT(*) FROM "{TABLE}"')
    return cur.fetchone()[0]


def _check_column(conn, column):
    """Reject names that are not actual columns in the records table."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def _quote_column(column):
    """Quote a validated SQL identifier."""
    return '"' + column.replace('"', '""') + '"'


def search_records(conn, column, text):
    """Return rows where the selected column contains the supplied text."""
    _check_column(conn, column)
    sql = f'SELECT rowid AS row_id, * FROM "{TABLE}" WHERE {_quote_column(column)} LIKE ?'
    return pd.read_sql_query(sql, conn, params=(f"%{text}%",))


def add_record(conn, values):
    """Insert one row using a dictionary of column/value pairs."""
    if not values:
        raise ValueError("At least one column value is required.")
    for column in values:
        _check_column(conn, column)
    names = ", ".join(_quote_column(column) for column in values)
    marks = ", ".join("?" for _ in values)
    cur = conn.cursor()
    cur.execute(f'INSERT INTO "{TABLE}" ({names}) VALUES ({marks})', tuple(values.values()))
    conn.commit()
    return cur.lastrowid


def update_record(conn, row_id, column, value):
    """Update one column of one row. Return the number of changed rows."""
    _check_column(conn, column)
    cur = conn.cursor()
    cur.execute(
        f'UPDATE "{TABLE}" SET {_quote_column(column)} = ? WHERE rowid = ?',
        (value, row_id),
    )
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id):
    """Delete one row by its row id. Return the number of deleted rows."""
    cur = conn.cursor()
    cur.execute(f'DELETE FROM "{TABLE}" WHERE rowid = ?', (row_id,))
    conn.commit()
    return cur.rowcount
