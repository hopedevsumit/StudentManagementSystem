from database import connect_database


def total_students():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    result = cursor.fetchone()

    print(
        "\nTotal Students:",
        result[0]
    )

    cursor.close()
    connection.close()


def students_by_course():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT
        c.course_name,
        COUNT(s.student_id)
    FROM courses c
    LEFT JOIN students s
    ON c.course_id = s.course_id
    GROUP BY c.course_id, c.course_name
    ORDER BY COUNT(s.student_id) DESC
    """

    cursor.execute(query)

    records = cursor.fetchall()

    print(
        "\n========== STUDENTS BY COURSE =========="
    )

    for record in records:

        print(
            record[0],
            ":",
            record[1]
        )

    cursor.close()
    connection.close()


def average_marks():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT
        ROUND(
            AVG(
                marks_obtained /
                total_marks * 100
            ),
            2
        )
    FROM marks
    """

    cursor.execute(query)

    result = cursor.fetchone()

    print(
        "\nAverage Marks:",
        result[0],
        "%"
    )

    cursor.close()
    connection.close()


def average_attendance():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT
        ROUND(
            AVG(
                attended_classes /
                total_classes * 100
            ),
            2
        )
    FROM attendance
    """

    cursor.execute(query)

    result = cursor.fetchone()

    print(
        "\nAverage Attendance:",
        result[0],
        "%"
    )

    cursor.close()
    connection.close()


def low_attendance_students():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT
        s.student_id,
        s.name,
        ROUND(
            SUM(a.attended_classes) /
            SUM(a.total_classes) * 100,
            2
        ) AS attendance_percentage

    FROM students s

    JOIN attendance a
    ON s.student_id = a.student_id

    GROUP BY
        s.student_id,
        s.name

    HAVING attendance_percentage < 75

    ORDER BY attendance_percentage
    """

    cursor.execute(query)

    records = cursor.fetchall()

    print(
        "\n========== BELOW 75% ATTENDANCE =========="
    )

    if not records:

        print(
            "No students below 75%."
        )

    else:

        for record in records:

            print(
                record[0],
                "-",
                record[1],
                "-",
                record[2],
                "%"
            )

    cursor.close()
    connection.close()


def top_students():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT
        s.student_id,
        s.name,

        ROUND(
            SUM(m.marks_obtained) /
            SUM(m.total_marks) * 100,
            2
        ) AS percentage

    FROM students s

    JOIN marks m
    ON s.student_id = m.student_id

    GROUP BY
        s.student_id,
        s.name

    ORDER BY percentage DESC

    LIMIT 10
    """

    cursor.execute(query)

    records = cursor.fetchall()

    print(
        "\n========== TOP 10 STUDENTS =========="
    )

    for record in records:

        print(
            record[0],
            "-",
            record[1],
            "-",
            record[2],
            "%"
        )

    cursor.close()
    connection.close()


def subject_performance():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT
        subject,

        ROUND(
            SUM(marks_obtained) /
            SUM(total_marks) * 100,
            2
        ) AS average_percentage

    FROM marks

    GROUP BY subject

    ORDER BY average_percentage DESC
    """

    cursor.execute(query)

    records = cursor.fetchall()

    print(
        "\n========== SUBJECT PERFORMANCE =========="
    )

    for record in records:

        print(
            record[0],
            ":",
            record[1],
            "%"
        )

    cursor.close()
    connection.close()


def reports_menu():

    while True:

        print("\n")
        print("================================")
        print("             REPORTS")
        print("================================")

        print("1. Total Students")
        print("2. Students by Course")
        print("3. Average Marks")
        print("4. Average Attendance")
        print("5. Students Below 75%")
        print("6. Top 10 Students")
        print("7. Subject Performance")
        print("8. Back")

        choice = input(
            "\nEnter your choice: "
        )

        if choice == "1":
            total_students()

        elif choice == "2":
            students_by_course()

        elif choice == "3":
            average_marks()

        elif choice == "4":
            average_attendance()

        elif choice == "5":
            low_attendance_students()

        elif choice == "6":
            top_students()

        elif choice == "7":
            subject_performance()

        elif choice == "8":
            break

        else:
            print("Invalid choice.")