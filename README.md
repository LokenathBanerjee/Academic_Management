# Student Academic Management & Analytics System

A compact Python, MySQL 8 and Streamlit portfolio project. No custom frontend or authentication. Synthetic data: 65 students, 3 departments, 6 courses, 130 enrollments, 1,300 attendance entries and 130 results (1,634 rows).

## Setup
1. Open `database.sql` in MySQL Workbench and execute the entire script.
2. Open `seed.sql` and execute once on the fresh database. Do not rerun on an already populated database.
3. In the project folder run `pip install -r requirements.txt`.
4. Run `python -m streamlit run app.py` and connect with your local MySQL username/password. The database is `academic_lite`.

## Files
- `app.py`: interface and forms; `db_connection.py`: connections, parameterized queries, commit/rollback; `queries.py`: analytical SQL.
- `database.sql`: six tables and constraints; `seed.sql`: sample data; `practice.sql`: interview queries.
- `data/`: CSV copies of the sample records. `generate_data.py`: deterministic generator (run only to regenerate sample files, not to change live database).

## Features
Student and course CRUD, enrollment creation, attendance and marks entry/update, dashboard, rankings, low attendance, failed results, above-average students, CSV export. Deleting a student or course also deletes dependent records after confirmation. Attendance below 75% and marks below 40 are illustrative academic thresholds. Ranking uses average available marks, not credit-weighted GPA. One academic period only.

## Verify
Run `python test_data.py` for dataset checks. In Workbench run `USE academic_lite; SELECT COUNT(*) FROM students;` (65 initially). Test adding a student, enrolling, recording attendance and marks, and viewing analytics. Live MySQL and browser testing must be performed locally.
