from database import connect_database

from validation import (
    get_positive_integer,
    get_positive_float,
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


def add_marks():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        print("\n========== ADD MARKS ==========")

        student_id = get_positive_integer(
            "Enter student ID: "
        )

        if not student_exists(cursor, student_id):

            print("Student not found.")
            return

        subject = get_non_empty_input(
            "Enter subject: "
        )

        marks_obtained = get_positive_float(
            "Enter marks obtained: "
        )

        total_marks = get_positive_float(
            "Enter total marks: "
        )

        if marks_obtained > total_marks:

            print(
                "Marks obtained cannot exceed total marks."
            )

            return

        exam_type = get_non_empty_input(
            "Enter exam type: "
        )

        query = """
        INSERT INTO marks
        (
            student_id,
            subject,
            marks_obtained,
            total_marks,
            exam_type
        )
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                student_id,
                subject,
                marks_obtained,
                total_marks,
                exam_type
            )
        )

        connection.commit()

        print(
            "Marks added successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def view_marks():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            m.mark_id,
            s.student_id,
            s.name,
            m.subject,
            m.marks_obtained,
            m.total_marks,
            m.exam_type,
            ROUND(
                m.marks_obtained /
                m.total_marks * 100,
                2
            )
        FROM marks m
        JOIN students s
        ON m.student_id = s.student_id
        ORDER BY s.student_id
        """

        cursor.execute(query)

        records = cursor.fetchall()

        print("\n========== MARKS ==========")

        if not records:

            print("No marks records found.")
            return

        for record in records:

            print("\n--------------------------------")

            print(
                "Mark ID:",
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
                "Marks:",
                record[4],
                "/",
                record[5]
            )

            print(
                "Exam:",
                record[6]
            )

            print(
                "Percentage:",
                record[7],
                "%"
            )

    except Exception as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def update_marks():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        mark_id = get_positive_integer(
            "Enter mark ID: "
        )

        cursor.execute(
            """
            SELECT mark_id
            FROM marks
            WHERE mark_id = %s
            """,
            (mark_id,)
        )

        record = cursor.fetchone()

        if not record:

            print("Marks record not found.")
            return

        marks_obtained = get_positive_float(
            "Enter new marks obtained: "
        )

        total_marks = get_positive_float(
            "Enter new total marks: "
        )

        if marks_obtained > total_marks:

            print(
                "Marks obtained cannot exceed total marks."
            )

            return

        exam_type = get_non_empty_input(
            "Enter exam type: "
        )

        cursor.execute(
            """
            UPDATE marks
            SET marks_obtained = %s,
                total_marks = %s,
                exam_type = %s
            WHERE mark_id = %s
            """,
            (
                marks_obtained,
                total_marks,
                exam_type,
                mark_id
            )
        )

        connection.commit()

        print(
            "Marks updated successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def delete_marks():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        mark_id = get_positive_integer(
            "Enter mark ID: "
        )

        cursor.execute(
            """
            SELECT subject
            FROM marks
            WHERE mark_id = %s
            """,
            (mark_id,)
        )

        record = cursor.fetchone()

        if not record:

            print("Marks record not found.")
            return

        if not confirm_action(
            "Delete this marks record?"
        ):
            print("Deletion cancelled.")
            return

        cursor.execute(
            """
            DELETE FROM marks
            WHERE mark_id = %s
            """,
            (mark_id,)
        )

        connection.commit()

        print(
            "Marks deleted successfully!"
        )

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def student_result():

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
            s.name,
            m.subject,
            m.marks_obtained,
            m.total_marks
        FROM marks m
        JOIN students s
        ON m.student_id = s.student_id
        WHERE s.student_id = %s
        """

        cursor.execute(
            query,
            (student_id,)
        )

        records = cursor.fetchall()

        if not records:

            print("No marks found.")
            return

        print(
            "\nStudent:",
            records[0][0]
        )

        obtained = 0
        total = 0

        for record in records:

            print(
                record[1],
                ":",
                record[2],
                "/",
                record[3]
            )

            obtained += float(record[2])
            total += float(record[3])

        percentage = (
            obtained / total
        ) * 100

        print(
            "\nOverall Percentage:",
            round(percentage, 2),
            "%"
        )

        if percentage >= 90:
            grade = "A+"

        elif percentage >= 80:
            grade = "A"

        elif percentage >= 70:
            grade = "B"

        elif percentage >= 60:
            grade = "C"

        elif percentage >= 50:
            grade = "D"

        else:
            grade = "F"

        print("Grade:", grade)

    except Exception as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()