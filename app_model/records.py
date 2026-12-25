"""CRUD functions for user-owned research notes, using SQL placeholders."""


def add_record(conn, user_id, country, note, priority="Normal"):
    cursor = conn.execute(
        "INSERT INTO research_notes (user_id, country, note, priority) VALUES (?, ?, ?, ?)",
        (int(user_id), country.strip(), note.strip(), priority),
    )
    conn.commit()
    return cursor.lastrowid


def get_all_records(conn, user_id):
    return conn.execute(
        "SELECT id, country, note, priority, created_at, updated_at FROM research_notes WHERE user_id = ? ORDER BY updated_at DESC, id DESC",
        (int(user_id),),
    ).fetchall()


def get_record(conn, user_id, record_id):
    return conn.execute(
        "SELECT id, country, note, priority FROM research_notes WHERE id = ? AND user_id = ?",
        (int(record_id), int(user_id)),
    ).fetchone()


def update_record(conn, user_id, record_id, country, note, priority):
    cursor = conn.execute(
        "UPDATE research_notes SET country = ?, note = ?, priority = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ? AND user_id = ?",
        (country.strip(), note.strip(), priority, int(record_id), int(user_id)),
    )
    conn.commit()
    return cursor.rowcount == 1


def delete_record(conn, user_id, record_id):
    cursor = conn.execute(
        "DELETE FROM research_notes WHERE id = ? AND user_id = ?",
        (int(record_id), int(user_id)),
    )
    conn.commit()
    return cursor.rowcount == 1


def replace_country_data(conn, dataframe):
    """Replace cached country statistics in SQLite using parameterised inserts."""
    columns = ["country", "continent", "cases", "deaths", "recovered", "tests", "population", "active"]
    rows = []
    for _, item in dataframe.iterrows():
        values = []
        for column in columns:
            value = item.get(column, "Unknown" if column in {"country", "continent"} else 0)
            if column in {"country", "continent"}:
                values.append(str(value) if value is not None else "Unknown")
            else:
                try:
                    values.append(int(float(value)))
                except (TypeError, ValueError):
                    values.append(0)
        rows.append(tuple(values))
    conn.execute("DELETE FROM country_data")
    conn.executemany(
        "INSERT INTO country_data (country, continent, cases, deaths, recovered, tests, population, active) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        rows,
    )
    conn.commit()
    return len(rows)


def get_country_data(conn):
    """Read the saved country dataset from SQLite as a list of rows."""
    return conn.execute(
        "SELECT country, continent, cases, deaths, recovered, tests, population, active, updated_at FROM country_data ORDER BY cases DESC"
    ).fetchall()
