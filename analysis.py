import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def analyze_data():

    try:
        df = pd.read_csv("students.csv")

        if df.empty:
            print("No student data available.")
            return

        # Cleaning data
        df = df.drop_duplicates()

        numeric_columns = [
            "marks",
            "attendance",
            "study_hours"
        ]

        for column in numeric_columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

        df = df.dropna()

        # Pandas grouping
        subject_average = df.groupby(
            "subject"
        )["marks"].mean()

        # NumPy statistics
        marks = df["marks"].to_numpy()

        average = np.mean(marks)
        standard_deviation = np.std(marks)

        print("\n===== CLASS ANALYSIS =====")
        print(f"Average Marks: {average:.2f}")
        print(f"Standard Deviation: {standard_deviation:.2f}")

        print("\nSubject-wise Average Marks:")
        print(subject_average)

        # Chart 1: Subject-wise Average Marks
        subject_average.plot(
            kind="bar",
            title="Subject-wise Average Marks"
        )

        plt.xlabel("Subjects")
        plt.ylabel("Average Marks")
        plt.tight_layout()
        plt.show()

        # Chart 2: Study Hours vs Marks
        plt.scatter(
            df["study_hours"],
            df["marks"]
        )

        plt.title("Study Hours vs Marks")
        plt.xlabel("Study Hours")
        plt.ylabel("Marks")
        plt.tight_layout()
        plt.show()

        # Chart 3: Marks Distribution
        plt.hist(
            df["marks"],
            bins=5
        )

        plt.title("Marks Distribution")
        plt.xlabel("Marks")
        plt.ylabel("Number of Students")
        plt.tight_layout()
        plt.show()

        # Insights
        strongest_subject = subject_average.idxmax()
        weakest_subject = subject_average.idxmin()

        below_attendance = df[
            df["attendance"] < 75
        ]

        with open("insights.txt", "w") as file:
            file.write("SMART STUDENT PERFORMANCE INSIGHTS\n")
            file.write("-----------------------------------\n")
            file.write(
                f"Class Average Marks: {average:.2f}\n"
            )
            file.write(
                f"Standard Deviation: {standard_deviation:.2f}\n"
            )
            file.write(
                f"Strongest Subject: {strongest_subject}\n"
            )
            file.write(
                f"Weakest Subject: {weakest_subject}\n"
            )
            file.write(
                f"Students below 75% attendance: "
                f"{len(below_attendance)}\n"
            )

        print("\nInsights saved in insights.txt")

    except FileNotFoundError:
        print("students.csv file not found.")

    except Exception as error:
        print(f"Analysis error: {error}")