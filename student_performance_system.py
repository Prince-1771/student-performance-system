"""
Student Performance System
--------------------------
A menu-based college project using Python basics up to dictionaries.

Concepts used:
- variables, input and print
- if / else and loops
- strings, lists, tuples
- dictionaries (student record + subject marks)
- simple functions to keep each task separate

Each student is stored as a dictionary inside a list:

    {
        "roll": 101,
        "name": "Aarav Patel",
        "marks": {"Python": 88, "Maths": 76, "Statistics": 91}
    }

Run:
    python student_performance_system.py
"""

# Fixed subjects for every student. A tuple is used because this list does not change.
SUBJECTS = ("Python", "Maths", "Statistics")
PASS_MARK = 40

# Sample records so the analysis options work as soon as the program starts.
students = [
    {"roll": 101, "name": "Aarav Patel", "marks": {"Python": 88, "Maths": 76, "Statistics": 91}},
    {"roll": 102, "name": "Diya Shah", "marks": {"Python": 92, "Maths": 89, "Statistics": 94}},
    {"roll": 103, "name": "Krish Mehta", "marks": {"Python": 67, "Maths": 71, "Statistics": 64}},
    {"roll": 104, "name": "Anaya Joshi", "marks": {"Python": 54, "Maths": 48, "Statistics": 61}},
    {"roll": 105, "name": "Rohan Desai", "marks": {"Python": 35, "Maths": 42, "Statistics": 38}},
    {"roll": 106, "name": "Myra Trivedi", "marks": {"Python": 78, "Maths": 83, "Statistics": 80}},
    {"roll": 107, "name": "Vivaan Rao", "marks": {"Python": 45, "Maths": 39, "Statistics": 52}},
    {"roll": 108, "name": "Siya Nair", "marks": {"Python": 96, "Maths": 91, "Statistics": 93}},
]


def read_text(message):
    """Keep asking until the user types something other than blank spaces."""
    while True:
        text = input(message).strip()
        if text != "":
            return text
        print("Input cannot be empty. Try again.")


def read_int(message):
    """Read a whole number. Reject letters and blank input."""
    while True:
        text = input(message).strip()
        if text.isdigit():
            return int(text)
        print("Please enter a valid whole number.")


def read_mark(subject):
    """Read one subject mark. Only 0 to 100 is accepted."""
    while True:
        text = input(f"Enter {subject} marks (0-100): ").strip()
        if text.isdigit():
            mark = int(text)
            if 0 <= mark <= 100:
                return mark
        print("Marks must be a whole number from 0 to 100.")


def find_student(roll):
    """Return the student dictionary for this roll, or None if roll is missing."""
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def total_marks(student):
    """Add marks of all subjects stored in the nested marks dictionary."""
    total = 0
    for subject in SUBJECTS:
        total = total + student["marks"][subject]
    return total


def percentage(student):
    """Percentage = total marks / maximum marks * 100."""
    maximum = 100 * len(SUBJECTS)
    return (total_marks(student) * 100) / maximum


def grade(student):
    """Convert percentage into a grade. A failed subject always means grade F."""
    if not is_pass(student):
        return "F"
    value = percentage(student)
    if value >= 90:
        return "A+"
    elif value >= 80:
        return "A"
    elif value >= 70:
        return "B"
    elif value >= 60:
        return "C"
    elif value >= 50:
        return "D"
    else:
        return "E"


def is_pass(student):
    """Pass only when every subject is at least the pass mark."""
    for subject in SUBJECTS:
        if student["marks"][subject] < PASS_MARK:
            return False
    return True


def result_text(student):
    if is_pass(student):
        return "Pass"
    return "Fail"


def sort_by_percentage(data):
    """
    Bubble sort, highest percentage first.
    A copy is sorted so the original student list stays in entry order.
    """
    ordered = data[:]
    n = len(ordered)
    for i in range(n):
        for j in range(0, n - i - 1):
            left = percentage(ordered[j])
            right = percentage(ordered[j + 1])
            if left < right:
                temp = ordered[j]
                ordered[j] = ordered[j + 1]
                ordered[j + 1] = temp
    return ordered


def print_line():
    print("-" * 96)


def show_table(data):
    """Print a table for the given list of student dictionaries."""
    if len(data) == 0:
        print("No student records to show.")
        return

    print_line()
    print(
        f"{'Roll':<8}{'Name':<20}{'Python':>10}{'Maths':>10}"
        f"{'Stats':>10}{'Total':>8}{'%':>8}{'Grade':>8}{'Result':>10}"
    )
    print_line()
    for student in data:
        marks = student["marks"]
        print(
            f"{student['roll']:<8}{student['name']:<20}"
            f"{marks['Python']:>10}{marks['Maths']:>10}{marks['Statistics']:>10}"
            f"{total_marks(student):>8}{percentage(student):>8.2f}"
            f"{grade(student):>8}{result_text(student):>10}"
        )
    print_line()


def show_one(student):
    """Print the full record of a single student."""
    print_line()
    print("Roll Number :", student["roll"])
    print("Name        :", student["name"])
    print("Marks")
    for subject in SUBJECTS:
        print(f"  {subject:<12}: {student['marks'][subject]}")
    print("Total       :", total_marks(student))
    print("Percentage  :", round(percentage(student), 2))
    print("Grade       :", grade(student))
    print("Result      :", result_text(student))
    print_line()


def add_student():
    """Create a new student dictionary and append it to the list."""
    print("\n--- Add Student ---")
    roll = read_int("Enter roll number: ")
    if find_student(roll) is not None:
        print("This roll number already exists.")
        return

    name = read_text("Enter student name: ").title()
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = read_mark(subject)

    student = {"roll": roll, "name": name, "marks": marks}
    students.append(student)
    print("Student added successfully.")
    show_one(student)


def view_all():
    print("\n--- All Students ---")
    show_table(students)
    print("Total students:", len(students))


def search_student():
    """Search by exact roll number or by part of the name."""
    print("\n--- Search Student ---")
    print("1. Search by roll number")
    print("2. Search by name")
    choice = read_text("Enter choice: ")

    if choice == "1":
        roll = read_int("Enter roll number: ")
        student = find_student(roll)
        if student is None:
            print("No student found with this roll number.")
        else:
            show_one(student)
        return

    if choice == "2":
        keyword = read_text("Enter name or part of name: ").lower()
        found = []
        for student in students:
            if keyword in student["name"].lower():
                found.append(student)
        if len(found) == 0:
            print("No student found with this name.")
        else:
            show_table(found)
        return

    print("Invalid choice.")


def update_marks():
    """Change one subject or all subjects for an existing roll number."""
    print("\n--- Update Marks ---")
    roll = read_int("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        print("No student found with this roll number.")
        return

    show_one(student)
    print("1. Update one subject")
    print("2. Update all subjects")
    choice = read_text("Enter choice: ")

    if choice == "1":
        print("Subjects:", ", ".join(SUBJECTS))
        subject_name = read_text("Enter subject name: ").title()
        # Statistics is stored with a capital S. Accept short form "Stats" too.
        if subject_name == "Stats":
            subject_name = "Statistics"
        if subject_name not in SUBJECTS:
            print("Unknown subject. Use Python, Maths, or Statistics.")
            return
        student["marks"][subject_name] = read_mark(subject_name)
        print("Marks updated.")
        show_one(student)
        return

    if choice == "2":
        for subject in SUBJECTS:
            student["marks"][subject] = read_mark(subject)
        print("All marks updated.")
        show_one(student)
        return

    print("Invalid choice.")


def delete_student():
    print("\n--- Delete Student ---")
    roll = read_int("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        print("No student found with this roll number.")
        return

    show_one(student)
    confirm = read_text("Type YES to delete this student: ")
    if confirm.upper() == "YES":
        students.remove(student)
        print("Student deleted.")
    else:
        print("Delete cancelled.")


def class_report():
    """Class summary: pass, fail, average, highest, lowest, and grade count."""
    print("\n--- Class Report ---")
    if len(students) == 0:
        print("No students available.")
        return

    pass_count = 0
    fail_count = 0
    percentage_sum = 0
    highest = students[0]
    lowest = students[0]
    # Dictionary used as a counter for each grade.
    grade_count = {"A+": 0, "A": 0, "B": 0, "C": 0, "D": 0, "E": 0, "F": 0}

    for student in students:
        value = percentage(student)
        percentage_sum = percentage_sum + value
        grade_count[grade(student)] = grade_count[grade(student)] + 1
        if is_pass(student):
            pass_count = pass_count + 1
        else:
            fail_count = fail_count + 1
        if value > percentage(highest):
            highest = student
        if value < percentage(lowest):
            lowest = student

    class_average = percentage_sum / len(students)
    pass_rate = (pass_count * 100) / len(students)

    print("Total students :", len(students))
    print("Passed         :", pass_count)
    print("Failed         :", fail_count)
    print("Pass rate      :", round(pass_rate, 2), "%")
    print("Class average  :", round(class_average, 2), "%")
    print(
        "Topper         :",
        highest["name"],
        "( Roll",
        str(highest["roll"]) + ",",
        str(round(percentage(highest), 2)) + "% )",
    )
    print(
        "Lowest         :",
        lowest["name"],
        "( Roll",
        str(lowest["roll"]) + ",",
        str(round(percentage(lowest), 2)) + "% )",
    )
    print("\nGrade distribution")
    for grade_name in ("A+", "A", "B", "C", "D", "E", "F"):
        print(f"  {grade_name:<3}: {grade_count[grade_name]}")


def subject_analysis():
    """Average, highest, and lowest marks for each subject."""
    print("\n--- Subject Analysis ---")
    if len(students) == 0:
        print("No students available.")
        return

    print_line()
    print(f"{'Subject':<14}{'Average':>10}{'Highest':>10}{'Lowest':>10}{'Topper':>20}")
    print_line()

    for subject in SUBJECTS:
        total = 0
        highest_student = students[0]
        lowest_student = students[0]
        for student in students:
            mark = student["marks"][subject]
            total = total + mark
            if mark > highest_student["marks"][subject]:
                highest_student = student
            if mark < lowest_student["marks"][subject]:
                lowest_student = student
        average = total / len(students)
        print(
            f"{subject:<14}{average:>10.2f}{highest_student['marks'][subject]:>10}"
            f"{lowest_student['marks'][subject]:>10}{highest_student['name']:>20}"
        )
    print_line()


def rank_list():
    """Show students ordered from rank 1 using bubble sort."""
    print("\n--- Rank List ---")
    if len(students) == 0:
        print("No students available.")
        return

    ordered = sort_by_percentage(students)
    print_line()
    print(f"{'Rank':<8}{'Roll':<8}{'Name':<20}{'%':>8}{'Grade':>8}{'Result':>10}")
    print_line()
    rank = 1
    for student in ordered:
        print(
            f"{rank:<8}{student['roll']:<8}{student['name']:<20}"
            f"{percentage(student):>8.2f}{grade(student):>8}{result_text(student):>10}"
        )
        rank = rank + 1
    print_line()


def show_menu():
    print("\n========== STUDENT PERFORMANCE SYSTEM ==========")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Update marks")
    print("5. Delete student")
    print("6. Class report")
    print("7. Subject analysis")
    print("8. Rank list")
    print("9. Exit")
    print("================================================")


def main():
    print("Student Performance System")
    print("Subjects:", ", ".join(SUBJECTS))
    print("Pass mark in each subject:", PASS_MARK)
    print("Sample students are already loaded. You can add your own too.")

    while True:
        show_menu()
        choice = read_text("Enter your choice (1-9): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            class_report()
        elif choice == "7":
            subject_analysis()
        elif choice == "8":
            rank_list()
        elif choice == "9":
            print("Thank you. Program closed.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 9.")


if __name__ == "__main__":
    main()
