from models import UGStudent
from storage import save_student, load_students
from analysis import analyze_data


class InvalidMarksError(Exception):
    pass


def get_marks():
    marks = float(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        raise InvalidMarksError(
            "Marks must be between 0 and 100."
        )

    return marks


def add_student():

    try:
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        branch = input("Enter Branch: ")

        student = UGStudent(
            roll_no,
            name,
            age,
            branch
        )

        student.display()

        subject = input("Enter Subject: ")
        marks = get_marks()

        attendance = float(
            input("Enter Attendance (%): ")
        )

        study_hours = float(
            input("Enter Study Hours per day: ")
        )

        if attendance < 0 or attendance > 100:
            raise ValueError(
                "Attendance must be between 0 and 100."
            )

        if study_hours < 0:
            raise ValueError(
                "Study hours cannot be negative."
            )

        student_data = {
            "roll_no": roll_no,
            "name": name,
            "age": age,
            "branch": branch,
            "subject": subject,
            "marks": marks,
            "attendance": attendance,
            "study_hours": study_hours
        }

        save_student(student_data)

        print("\nStudent data saved successfully!")

    except ValueError as error:
        print(f"Invalid input: {error}")

    except InvalidMarksError as error:
        print(f"Invalid marks: {error}")


def view_students():

    students = load_students()

    if not students:
        print("\nNo student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print(
            f"\nRoll No: {student['roll_no']}"
        )
        print(
            f"Name: {student['name']}"
        )
        print(
            f"Subject: {student['subject']}"
        )
        print(
            f"Marks: {student['marks']}"
        )
        print(
            f"Attendance: {student['attendance']}%"
        )
        print(
            f"Study Hours: {student['study_hours']}"
        )


def search_student():

    students = load_students()

    if not students:
        print("\nNo records available.")
        return

    roll_no = input("Enter Roll No to search: ")

    found = False

    for student in students:

        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print(f"Name: {student['name']}")
            print(f"Subject: {student['subject']}")
            print(f"Marks: {student['marks']}")
            print(
                f"Attendance: {student['attendance']}%"
            )
            print(
                f"Study Hours: {student['study_hours']}"
            )

            found = True

    if not found:
        print("Student not found.")


def main():

    while True:

        print("\n================================")
        print(" SMART STUDENT ANALYZER")
        print("================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Analyze Performance")
        print("5. Exit")

        try:
            choice = int(
                input("\nEnter your choice: ")
            )

            if choice == 1:
                add_student()

            elif choice == 2:
                view_students()

            elif choice == 3:
                search_student()

            elif choice == 4:
                analyze_data()

            elif choice == 5:
                print("Thank you!")
                break

            else:
                print("Please enter a number between 1 and 5.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()