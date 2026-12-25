# Technical report — writing checklist (not a completed report)

Use the Project Report Template from Moodle. The coursework brief sets a target of approximately 1,250–2,300 words, excluding tables, code and references. Write the report in your own words: the brief says GenAI must not write whole report sections, and you must be able to explain every part of your code.

Suggested structure and approximate word budget:

| Section | Suggested words | Evidence to explain in your own words |
|---|---:|---|
| Introduction and requirements | 100–150 | Purpose of the COVID-19 Country Explorer and user tasks. |
| Program flow and architecture | 180–250 | How `main.py`, `app_model/`, `pages/` and `fetch_data.py` work together. |
| Data source and cleaning | 150–220 | disease.sh endpoint, JSON-to-DataFrame conversion, selected columns, missing-value handling, saved CSV, transfer into SQLite and API failure behaviour. |
| Classes and objects | 120–180 | `CountryRecord`, its attributes, `from_mapping`, `fatality_rate`, and where an object is used. |
| Authentication and security | 180–250 | bcrypt hash, salt, `checkpw`, SQLite user table, session state, parameterised SQL, user-specific record filters and secrets. |
| Database and CRUD | 150–220 | Tables, connection, placeholders, create/read/update/delete and why `WHERE` conditions matter. |
| Streamlit and analysis | 120–180 | Reruns, protected pages, dashboard metrics/charts and filters. |
| Testing | 150–220 | At least 8 tests: what each tests, expected result, edge cases and why temporary DBs/data are used. |
| Reflection and improvements | 100–150 | A real bug you personally encountered, your fix, limitations and realistic next improvements. |
| References | as needed | API documentation, course materials and any other sources actually used. |

Before writing, run the app and tests and record what genuinely works. Do not claim a feature was tested, deployed or fixed unless you personally verified it. Adapt the report to the official template and your actual run results.
