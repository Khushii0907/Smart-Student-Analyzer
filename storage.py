import csv
import os


FILE_NAME = "students.csv"


def save_student(student_data):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "roll_no",
                "name",
                "age",
                "branch",
                "subject",
                "marks",
                "attendance",
                "study_hours"
            ]
        )

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writeheader()

        writer.writerow(student_data)


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)