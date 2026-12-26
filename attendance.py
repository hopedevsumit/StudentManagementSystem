from database import connect_database

from validation import (
    get_positive_integer,
    get_non_negative_integer,
    get_non_empty_input,
    confirm_action
)


def student_exists(cursor, student_id):

    cursor.execute(
        """
        SELECT student_id
        FROM students
        WHERE student_id = %s
        """,
        (student_id,)
    )

    return cursor.fetchone() is not None


def add_attendance():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        print("\n========== ADD ATTENDANCE ==========")

        student_id = get_positive_integer(
            "Enter student ID: "
        )

        if not student_exists(cursor, student_id):

            print("Student not found.")
            return

        subject = get_non_empty_input(
            "Enter subject: "
        )

        total_classes = get_positive_integer(
            "Enter total classes: "
        )

        attended_classes = get_non_negative_integer(
            "Enter attended classes: "
        )

        if attended_classes > total_classes:

            print(
                "Attended classes cannot exceed total classes."
            )

            return

        query = """
        INSERT INTO attendance
        (
            student_id,
            subject,
            total_classes,
            attended_classes
        )
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                student_id,
                subject,
                total_classes,
                attended_classes
            )
        )

        connection.commit()

        print(
            "Attendance added successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def view_attendance():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            a.attendance_id,
            s.student_id,
            s.name,
            a.subject,
            a.total_classes,
            a.attended_classes,
            ROUND(
                a.attended_classes /
                a.total_classes * 100,
                2
            )
        FROM attendance a
        JOIN students s
        ON a.student_id = s.student_id
        ORDER BY s.student_id
        """

        cursor.execute(query)

        records = cursor.fetchall()

        print("\n========== ATTENDANCE ==========")

        if not records:

            print("No attendance records.")
            return

        for record in records:

            print("\n--------------------------------")

            print(
                "Attendance ID:",
                record[0]
            )

            print(
                "Student ID:",
                record[1]
            )

            print(
                "Student:",
                record[2]
            )

            print(
                "Subject:",
                record[3]
            )

            print(
                "Total Classes:",
                record[4]
            )

            print(
                "Attended:",
                record[5]
            )

            print(
                "Attendance:",
                record[6],
                "%"
            )

    except Exception as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def update_attendance():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        attendance_id = get_positive_integer(
            "Enter attendance ID: "
        )

        cursor.execute(
            """
            SELECT
                total_classes,
                attended_classes
            FROM attendance
            WHERE attendance_id = %s
            """,
            (attendance_id,)
        )

        record = cursor.fetchone()

        if not record:

            print("Attendance record not found.")
            return

        total_classes = get_positive_integer(
            "Enter new total classes: "
        )

        attended_classes = get_non_negative_integer(
            "Enter new attended classes: "
        )

        if attended_classes > total_classes:

            print(
                "Attended classes cannot exceed total classes."
            )

            return

        cursor.execute(
            """
            UPDATE attendance
            SET total_classes = %s,
                attended_classes = %s
            WHERE attendance_id = %s
            """,
            (
                total_classes,
                attended_classes,
                attendance_id
            )
        )

        connection.commit()

        print(
            "Attendance updated successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def delete_attendance():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        attendance_id = get_positive_integer(
            "Enter attendance ID: "
        )

        cursor.execute(
            """
            SELECT subject
            FROM attendance
            WHERE attendance_id = %s
            """,
            (attendance_id,)
        )

        record = cursor.fetchone()

        if not record:

            print("Attendance record not found.")
            return

        if not confirm_action(
            "Delete this attendance record?"
        ):
            print("Deletion cancelled.")
            return

        cursor.execute(
            """
            DELETE FROM attendance
            WHERE attendance_id = %s
            """,
            (attendance_id,)
        )

        connection.commit()

        print(
            "Attendance deleted successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()