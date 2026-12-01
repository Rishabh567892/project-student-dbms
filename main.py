import mysql.connector


# Change these values to match your local MySQL setup.
MYSQL_HOST = "localhost"
MYSQL_PORT = 3306
MYSQL_USER = "root"
MYSQL_PASSWORD = ""
MYSQL_DATABASE = "student_database"


def connect_database():
    server = mysql.connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
    )
    try:
        cursor = server.cursor()
        try:
            cursor.execute("CREATE DATABASE IF NOT EXISTS `{}`".format(MYSQL_DATABASE))
        finally:
            cursor.close()
    finally:
        server.close()

    return mysql.connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE,
    )


def create_students_table(connection):
    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                student_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                age INT NOT NULL,
                grade VARCHAR(50) NOT NULL
            )
            """
        )
        connection.commit()
    finally:
        cursor.close()


def add_student(connection, name, age, grade):
    cursor = connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)",
            (name, age, grade),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        cursor.close()


def list_students(connection):
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT student_id, name, age, grade FROM students ORDER BY student_id"
        )
        return cursor.fetchall()
    finally:
        cursor.close()


def find_student(connection, student_id):
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT student_id, name, age, grade FROM students WHERE student_id = %s",
            (student_id,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()


def update_student(connection, student_id, name, age, grade):
    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            UPDATE students
            SET name = %s, age = %s, grade = %s
            WHERE student_id = %s
            """,
            (name, age, grade, student_id),
        )
        connection.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()


def delete_student(connection, student_id):
    cursor = connection.cursor()
    try:
        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,),
        )
        connection.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()


def read_student_details():
    name = input("Student name: ").strip()
    if not name or len(name) > 100:
        raise ValueError("Name must contain 1 to 100 characters.")

    age_text = input("Age: ").strip()
    if not age_text.isdigit() or int(age_text) < 1:
        raise ValueError("Age must be a positive whole number.")

    grade = input("Grade: ").strip()
    if not grade or len(grade) > 50:
        raise ValueError("Grade must contain 1 to 50 characters.")

    return name, int(age_text), grade


def read_student_id():
    value = input("Student ID: ").strip()
    if not value.isdigit() or int(value) < 1:
        raise ValueError("Student ID must be a positive whole number.")
    return int(value)


def print_students(students):
    if not students:
        print("No students found.")
        return

    print("{:<10} {:<30} {:<8} {}".format("ID", "NAME", "AGE", "GRADE"))
    print("-" * 60)
    for student_id, name, age, grade in students:
        print("{:<10} {:<30} {:<8} {}".format(student_id, name, age, grade))


def run_cli(connection):
    actions = {
        "1": ("Add student", lambda: add_student_from_input(connection)),
        "2": ("List students", lambda: print_students(list_students(connection))),
        "3": ("Find student by ID", lambda: find_student_from_input(connection)),
        "4": ("Update student", lambda: update_student_from_input(connection)),
        "5": ("Delete student", lambda: delete_student_from_input(connection)),
    }

    while True:
        print("\n=== School Student Database ===")
        for option, (description, _) in actions.items():
            print("{}. {}".format(option, description))
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            return

        action = actions.get(choice)
        if action is None:
            print("Invalid option. Choose one of the listed numbers.")
            continue

        try:
            action[1]()
        except ValueError as error:
            print("Input error: {}".format(error))
        except mysql.connector.Error as error:
            print("Database error: {}".format(error))


def add_student_from_input(connection):
    student_id = add_student(connection, *read_student_details())
    print("Student added with ID {}.".format(student_id))


def find_student_from_input(connection):
    student = find_student(connection, read_student_id())
    if student is None:
        print("Student not found.")
    else:
        print_students([student])


def update_student_from_input(connection):
    student_id = read_student_id()
    if find_student(connection, student_id) is None:
        print("Student not found.")
        return

    update_student(connection, student_id, *read_student_details())
    print("Student updated.")


def delete_student_from_input(connection):
    student_id = read_student_id()
    if delete_student(connection, student_id):
        print("Student deleted.")
    else:
        print("Student not found.")


def main():
    connection = None
    try:
        connection = connect_database()
        create_students_table(connection)
        print("Connected to the student database.")
        run_cli(connection)
    except mysql.connector.Error as error:
        print("Unable to connect to or use MySQL: {}".format(error))
    except KeyboardInterrupt:
        print("\nExiting.")
    finally:
        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
