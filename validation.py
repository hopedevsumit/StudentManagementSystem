import re
from datetime import datetime


def get_non_empty_input(message):

    while True:

        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty.")


def get_integer(message):

    while True:

        try:

            value = int(input(message))

            return value

        except ValueError:

            print("Please enter a valid number.")


def get_positive_integer(message):

    while True:

        value = get_integer(message)

        if value > 0:
            return value

        print("Please enter a number greater than 0.")


def get_non_negative_integer(message):

    while True:

        value = get_integer(message)

        if value >= 0:
            return value

        print("Please enter 0 or a positive number.")


def get_float(message):

    while True:

        try:

            value = float(input(message))

            return value

        except ValueError:

            print("Please enter a valid number.")


def get_positive_float(message):

    while True:

        value = get_float(message)

        if value > 0:
            return value

        print("Please enter a number greater than 0.")


def get_date(message):

    while True:

        date_text = input(message).strip()

        try:

            datetime.strptime(
                date_text,
                "%Y-%m-%d"
            )

            return date_text

        except ValueError:

            print(
                "Invalid date. Use YYYY-MM-DD."
            )


def get_phone(message):

    while True:

        phone = input(message).strip()

        if phone.isdigit() and len(phone) == 10:
            return phone

        print(
            "Phone number must contain exactly 10 digits."
        )


def get_email(message):

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    while True:

        email = input(message).strip()

        if re.match(pattern, email):
            return email

        print("Please enter a valid email address.")


def confirm_action(message):

    while True:

        answer = input(
            f"{message} (yes/no): "
        ).lower().strip()

        if answer in ["yes", "y"]:
            return True

        if answer in ["no", "n"]:
            return False

        print("Please enter yes or no.")