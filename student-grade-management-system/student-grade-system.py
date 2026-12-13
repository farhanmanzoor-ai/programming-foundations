
# ============================================================
#              STUDENT GRADE MANAGEMENT SYSTEM
# ============================================================
# Author       : Farhan Manzoor
# Degree       : BSc Artificial Intelligence
# Language     : Python
# Version      : 1.0
# Description  : Manage students, marks, grades and results.
# ============================================================

# -------------------- CONSTANTS -----------------------------

SUBJECTS = [
    "Mathematics",
    "English",
    "Computer Science",
    "Physics",
    "Chemistry"
]

TOTAL_MARKS = 500

students = []

# -------------------- DISPLAY HEADER -------------------------

def display_header():

    print("\n" + "=" * 60)
    print("          STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 60)

# -------------------- CALCULATE GRADE ------------------------

def calculate_grade(percentage):

    if percentage >= 90:
        return "O - Outstanding"

    elif percentage >= 80:
        return "A - Excellent"

    elif percentage >= 70:
        return "B - Very Good"

    elif percentage >= 60:
        return "C - Good"

    elif percentage >= 50:
        return "D - Average"

    else:
        return "F - Fail"

# -------------------- CALCULATE RESULT -----------------------

def calculate_result(marks):

    total = sum(marks.values())

    percentage = (total / TOTAL_MARKS) * 100

    grade = calculate_grade(percentage)

    passed = all(mark >= 33 for mark in marks.values())

    if passed:
        status = "PASS"
    else:
        status = "FAIL"

    return total, percentage, grade, status

# -------------------- ADD STUDENT ---------------------------

def add_student():

    display_header()

    print("\n              ADD NEW STUDENT")
    print("-" * 60)

    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

    roll = input("Enter roll number: ").strip()

    if not roll:
        print("Error: Roll number cannot be empty.")
        return

    # Check duplicate roll number

    for student in students:

        if student["roll"] == roll:

            print("\nError: Roll number already exists!")
            return

    marks = {}

    print("\nEnter marks for each subject (0-100)")

    # Take marks from user

    for subject in SUBJECTS:

        while True:

            try:

                mark = float(
                    input(f"{subject}: ")
                )

                if 0 <= mark <= 100:

                    marks[subject] = mark
                    break

                else:

                    print("Invalid marks! Enter between 0 and 100.")

            except ValueError:

                print("Please enter a valid number.")

    # Calculate student result

    total, percentage, grade, status = calculate_result(marks)

    # Store student information

    student = {

        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "status": status

    }

    students.append(student)

    print("\n" + "-" * 60)
    print("Student added successfully!")
    print("-" * 60)

    print("Name       :", name)
    print("Roll Number:", roll)
    print("Total      :", total, "/", TOTAL_MARKS)
    print("Percentage :", f"{percentage:.2f}%")
    print("Grade      :", grade)
    print("Result     :", status)

# -------------------- SEARCH STUDENT ------------------------

def search_student():

    display_header()

    print("\n             SEARCH STUDENT")
    print("-" * 60)

    roll = input("Enter student roll number: ").strip()

    for student in students:

        if student["roll"] == roll:

            print("\nStudent Found!")

            print("Name       :", student["name"])
            print("Roll Number:", student["roll"])
            print("Percentage :", f"{student['percentage']:.2f}%")
            print("Grade      :", student["grade"])
            print("Result     :", student["status"])

            return student

    print("\nStudent not found!")

    return None

# -------------------- REPORT CARD ---------------------------

def generate_report_card():

    display_header()

    print("\n            STUDENT REPORT CARD")
    print("-" * 60)

    student = search_student()

    if student is None:
        return

    print("\n" + "=" * 60)
    print("                 OFFICIAL REPORT CARD")
    print("=" * 60)

    print("Student Name :", student["name"])
    print("Roll Number  :", student["roll"])

    print("-" * 60)

    print(f"{'SUBJECT':<30}{'MARKS':>10}")
    print("-" * 60)

    for subject, mark in student["marks"].items():

        print(f"{subject:<30}{mark:>10.2f}")

    print("-" * 60)

    print("Total Marks :", student["total"], "/", TOTAL_MARKS)

    print("Percentage  :",
          f"{student['percentage']:.2f}%")

    print("Grade       :", student["grade"])

    print("Final Result:", student["status"])

    print("=" * 60)

# -------------------- VIEW ALL STUDENTS ---------------------

def view_all_students():

    display_header()

    print("\n              ALL STUDENT RECORDS")
    print("-" * 75)

    if not students:

        print("No student records available.")
        return

    print(
        f"{'NAME':<20}"
        f"{'ROLL':<12}"
        f"{'TOTAL':<10}"
        f"{'PERCENTAGE':<14}"
        f"{'GRADE':<8}"
        f"{'RESULT'}"
    )

    print("-" * 75)

    for student in students:

        print(
            f"{student['name']:<20}"
            f"{student['roll']:<12}"
            f"{student['total']:<10.1f}"
            f"{student['percentage']:<14.2f}"
            f"{student['grade'][:1]:<8}"
            f"{student['status']}"
        )

    print("-" * 75)

# -------------------- CLASS STATISTICS ---------------------

def class_statistics():

    display_header()

    print("\n             CLASS PERFORMANCE")
    print("-" * 60)

    if not students:

        print("No student records available.")
        return

    total_students = len(students)

    average = sum(
        student["percentage"] for student in students
    ) / total_students

    topper = max(
        students,
        key=lambda student: student["percentage"]
    )

    passed = sum(
        student["status"] == "PASS"
        for student in students
    )

    failed = total_students - passed

    print("Total Students :", total_students)

    print("Class Average  :", f"{average:.2f}%")

    print("Passed Students:", passed)

    print("Failed Students:", failed)

    print("\nCLASS TOPPER")

    print("Name       :", topper["name"])

    print("Roll Number:", topper["roll"])

    print("Percentage :", f"{topper['percentage']:.2f}%")

    print("Grade      :", topper["grade"])

# -------------------- DELETE STUDENT -----------------------

def delete_student():

    display_header()

    print("\n             DELETE STUDENT")
    print("-" * 60)

    roll = input("Enter roll number to delete: ").strip()

    for student in students:

        if student["roll"] == roll:

            confirmation = input(
                "Are you sure you want to delete this student? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                students.remove(student)

                print("\nStudent deleted successfully!")

            else:

                print("\nDeletion cancelled.")

            return

    print("\nStudent not found!")

# -------------------- MAIN MENU -----------------------------

def main():

    while True:

        display_header()

        print("\nMAIN MENU")
        print("-" * 60)

        print("1. Add New Student")
        print("2. Search Student")
        print("3. Generate Report Card")
        print("4. View All Students")
        print("5. Class Statistics")
        print("6. Delete Student")
        print("7. Exit")

        print("-" * 60)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":

            add_student()

        elif choice == "2":

            search_student()

        elif choice == "3":

            generate_report_card()

        elif choice == "4":

            view_all_students()

        elif choice == "5":

            class_statistics()

        elif choice == "6":

            delete_student()

        elif choice == "7":

            print("\nThank you for using Student Grade Management System!")

            print("Developed by Farhan Manzoor.")

            break

        else:

            print("\nInvalid choice! Please select between 1 and 7.")

        input("\nPress Enter to return to the main menu...")

# -------------------- PROGRAM START -------------------------

if __name__ == "__main__":

    main()

# ============================================================
#                    END OF PROJECT
# ============================================================