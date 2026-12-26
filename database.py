import mysql.connector
from mysql.connector import Error


def connect_database():

    try:

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="24Oct2002",
            database="student_management_2"
        )

        if connection.is_connected():
            return connection

    except Error as e:

        print("Database connection error:", e)

    return None


# Test database connection
connection = connect_database()

if connection:
    print("Connected")
else:
    print("Connection failed")