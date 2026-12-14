# Student Academic Management & Analytics System

A Python, MySQL 8, and Streamlit-based application for managing student academic records and analyzing academic performance.

**Live Demo:** [Open Application](https://lokenath-academicmanagement.streamlit.app/)

## Features
- Student and course CRUD operations.
- Enrollment management.
- Attendance and marks entry/update.
- Analytics dashboard and student rankings.
- Low attendance and failed-result detection.
- Above-average student analysis.
- CSV export.

## Tech Stack
- Python
- MySQL 8
- Streamlit
- SQL

## Dataset
Synthetic dataset containing:
- 65 Students
- 3 Departments
- 6 Courses
- 130 Enrollments
- 1,300 Attendance Entries
- 130 Results

## Setup

1. Execute `database.sql` in MySQL Workbench.
2. Execute `seed.sql` once on the fresh database.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure your MySQL credentials.
5. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

Database name: `academic_lite`

## Project Structure

- `app.py` – Streamlit interface
- `db_connection.py` – Database connection and operations
- `queries.py` – Analytical SQL queries
- `database.sql` – Database schema
- `seed.sql` – Sample data
- `practice.sql` – SQL practice queries
- `data/` – CSV datasets
- `test_data.py` – Dataset validation

**Note:** All data is synthetic. Attendance below 75% and marks below 40 are illustrative academic thresholds.
