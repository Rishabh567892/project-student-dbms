# School Student Database

A menu-driven command-line application for managing school student records in
MySQL. It supports creating, listing, looking up, updating, and deleting
students. The students table and database are created automatically when the
application connects.

## Requirements

- Python 3
- A running MySQL server and a MySQL account with permission to create a database
- `mysql-connector-python` (the only non-standard-library dependency)

## Setup

From this project directory, install the connector:

```powershell
python -m pip install -r requirements.txt
```

The connection settings are the variables at the beginning of `main.py`:
`MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD`, and
`MYSQL_DATABASE`. They default to `localhost:3306`, user `root`, an empty
password, and database `student_database`. Change `MYSQL_PASSWORD` to your
local MySQL password if needed.

Start the application:

```powershell
python main.py
```

## Menu

- `1` Add a student
- `2` List all students
- `3` Find a student by ID
- `4` Update a student
- `5` Delete a student
- `0` Exit

Each student record has an automatically assigned ID, name, age, and grade.
