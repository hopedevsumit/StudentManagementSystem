from database import connect_database

from validation import (
    get_non_empty_input,
    get_date,
    get_phone,
    get_email,
    get_positive_integer,
    confirm_action
)


def add_student():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        print("\n========== ADD STUDENT ==========")

        name = get_non_empty_input(
            "Enter student name: "
        )

        gender = get_non_empty_input(
            "Enter gender: "
        )

        dob = get_date(
            "Enter date of birth (YYYY-MM-DD): "
        )

        phone = get_phone(
            "Enter phone number: "
        )

        email = get_email(
            "Enter email: "
        )

        course_id = get_positive_integer(
            "Enter course ID: "
        )

        admission_date = get_date(
            "Enter admission date (YYYY-MM-DD): "
        )

        # Check course

        cursor.execute(
            """
            SELECT course_id
            FROM courses
            WHERE course_id = %s
            """,
            (course_id,)
        )

        course = cursor.fetchone()

        if course is None:

            print("Invalid course ID.")
            return

        # Check duplicate phone

        cursor.execute(
            """
            SELECT student_id
            FROM students
            WHERE phone = %s
            """,
            (phone,)
        )

        existing = cursor.fetchone()

        if existing:

            print(
                "A student with this phone number already exists."
            )

            return

        query = """
        INSERT INTO students
        (
            name,
            gender,
            dob,
            phone,
            email,
            course_id,
            admission_date
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                name,
                gender,
                dob,
                phone,
                email,
                course_id,
                admission_date
            )
        )

        connection.commit()

        print(
            "Student added successfully!"
        )

        print(
            "Student ID:",
            cursor.lastrowid
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def view_students():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            s.student_id,
            s.name,
            s.gender,
            s.phone,
            s.email,
            c.course_name
        FROM students s
        LEFT JOIN courses c
        ON s.course_id = c.course_id
        ORDER BY s.student_id
        """

        cursor.execute(query)

        students = cursor.fetchall()

        print("\n========== ALL STUDENTS ==========")

        if not students:

            print("No students found.")
            return

        for student in students:

            print("\n--------------------------------")
            print("Student ID :", student[0])
            print("Name       :", student[1])
            print("Gender     :", student[2])
            print("Phone      :", student[3])
            print("Email      :", student[4])
            print("Course     :", student[5])

    except Exception as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def search_student():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        student_id = get_positive_integer(
            "Enter student ID: "
        )

        query = """
        SELECT
            s.student_id,
            s.name,
            s.gender,
            s.dob,
            s.phone,
            s.email,
            c.course_name,
            c.department,
            s.admission_date
        FROM students s
        LEFT JOIN courses c
        ON s.course_id = c.course_id
        WHERE s.student_id = %s
        """

        cursor.execute(
            query,
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:

            print("Student not found.")
            return

        print("\n========== STUDENT DETAILS ==========")

        print("Student ID :", student[0])
        print("Name       :", student[1])
        print("Gender     :", student[2])
        print("DOB        :", student[3])
        print("Phone      :", student[4])
        print("Email      :", student[5])
        print("Course     :", student[6])
        print("Department :", student[7])
        print("Admission  :", student[8])

    except Exception as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def update_student():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        student_id = get_positive_integer(
            "Enter student ID: "
        )

        cursor.execute(
            """
            SELECT name, phone, email
            FROM students
            WHERE student_id = %s
            """,
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:

            print("Student not found.")
            return

        print("\nCurrent details:")
        print("Name :", student[0])
        print("Phone:", student[1])
        print("Email:", student[2])

        phone = get_phone(
            "Enter new phone number: "
        )

        email = get_email(
            "Enter new email: "
        )

        query = """
        UPDATE students
        SET phone = %s,
            email = %s
        WHERE student_id = %s
        """

        cursor.execute(
            query,
            (phone, email, student_id)
        )

        connection.commit()

        print(
            "Student updated successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def delete_student():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        student_id = get_positive_integer(
            "Enter student ID: "
        )

        cursor.execute(
            """
            SELECT name
            FROM students
            WHERE student_id = %s
            """,
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:

            print("Student not found.")
            return

        print(
            "Student:",
            student[0]
        )

        if not confirm_action(
            "Are you sure you want to delete this student?"
        ):
            print("Deletion cancelled.")
            return

        cursor.execute(
            """
            DELETE FROM students
            WHERE student_id = %s
            """,
            (student_id,)
        )

        connection.commit()

        print(
            "Student deleted successfully!"
        )

    except Exception as e:

        connection.rollback()

        print(
            "Unable to delete student."
        )

        print(
            "Reason:",
            e
        )

    finally:

        cursor.close()
        connection.close()