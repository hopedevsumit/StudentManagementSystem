from database import connect_database


def add_subject(subject_name, course_id):

    connection = connect_database()

    if connection is None:
        return False, "Database connection failed."

    try:

        cursor = connection.cursor()

        query = """
        INSERT INTO subjects
        (subject_name, course_id)
        VALUES (%s, %s)
        """

        cursor.execute(query, (subject_name, course_id))

        connection.commit()

        return True, "Subject added successfully."

    except Exception as e:

        connection.rollback()

        return False, str(e)

    finally:

        cursor.close()
        connection.close()


def get_subjects():

    connection = connect_database()

    if connection is None:
        return []

    try:

        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            s.subject_id,
            s.subject_name,
            c.course_name
        FROM subjects s
        JOIN courses c
            ON s.course_id = c.course_id
        ORDER BY s.subject_id
        """

        cursor.execute(query)

        return cursor.fetchall()

    except Exception as e:

        print("Error:", e)

        return []

    finally:

        cursor.close()
        connection.close()


def get_subjects_by_course(course_id):

    connection = connect_database()

    if connection is None:
        return []

    try:

        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT subject_id, subject_name
        FROM subjects
        WHERE course_id = %s
        ORDER BY subject_name
        """

        cursor.execute(query, (course_id,))

        return cursor.fetchall()

    except Exception as e:

        print("Error:", e)

        return []

    finally:

        cursor.close()
        connection.close()