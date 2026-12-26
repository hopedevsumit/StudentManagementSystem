from database import connect_database
from validation import get_non_empty_input, confirm_action


def add_course():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        print("\n========== ADD COURSE ==========")

        course_name = get_non_empty_input(
            "Enter course name: "
        )

        department = get_non_empty_input(
            "Enter department: "
        )

        query = """
        INSERT INTO courses
        (course_name, department)
        VALUES (%s, %s)
        """

        cursor.execute(
            query,
            (course_name, department)
        )

        connection.commit()

        print("Course added successfully!")

    except Exception as e:

        connection.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def view_courses():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            course_id,
            course_name,
            department
        FROM courses
        ORDER BY course_id
        """

        cursor.execute(query)

        courses = cursor.fetchall()

        print("\n========== COURSES ==========")

        if not courses:

            print("No courses found.")
            return

        print(
            f"{'ID':<5}"
            f"{'Course':<40}"
            f"{'Department':<25}"
        )

        print("-" * 70)

        for course in courses:

            print(
                f"{course[0]:<5}"
                f"{course[1]:<40}"
                f"{course[2]:<25}"
            )

    except Exception as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


def delete_course():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        course_id = int(
            input("Enter course ID: ")
        )

        cursor.execute(
            """
            SELECT course_name
            FROM courses
            WHERE course_id = %s
            """,
            (course_id,)
        )

        course = cursor.fetchone()

        if course is None:

            print("Course not found.")
            return

        print("Course:", course[0])

        if not confirm_action(
            "Are you sure you want to delete this course?"
        ):
            print("Deletion cancelled.")
            return

        cursor.execute(
            """
            DELETE FROM courses
            WHERE course_id = %s
            """,
            (course_id,)
        )

        connection.commit()

        print("Course deleted successfully!")

    except Exception as e:

        connection.rollback()

        print(
            "Unable to delete course."
        )

        print(
            "Reason:",
            e
        )

    finally:

        cursor.close()
        connection.close()