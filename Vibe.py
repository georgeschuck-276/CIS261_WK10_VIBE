# George Schuck
# CIS261
# WK10 VIBE Coding 

import os
import sys


def calculate_average(test1: float, test2: float, test3: float) -> float:
    """Calculate the arithmetic mean of three float test scores."""
    return (test1 + test2 + test3) / 3.0


def determine_letter_grade(average: float) -> str:
    """Return the letter grade based on the numeric average."""
    if average >= 90.0:
        return "A"
    elif average >= 80.0:
        return "B"
    elif average >= 70.0:
        return "C"
    elif average >= 60.0:
        return "D"
    else:
        return "F"


def get_valid_score(prompt: str) -> float:
    """Prompt until a valid float score between 0.0 and 100.0 is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            score = float(raw)
            if 0.0 <= score <= 100.0:
                return score
            print("Please enter a score between 0.00 and 100.00.")
        except ValueError:
            print("Invalid input. Please enter a valid number for the test score.")


def get_non_empty_string(prompt: str) -> str:
    """Prompt until a non-empty string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def add_students(students: list[dict]) -> None:
    """Prompt for one or more students and append dictionaries to students."""
    while True:
        print("\n--- Add Student Record ---")
        name: str = get_non_empty_string("Enter student name: ")
        student_id: str = get_non_empty_string("Enter student ID: ")

        test1: float = get_valid_score("Enter Test 1 score: ")
        test2: float = get_valid_score("Enter Test 2 score: ")
        test3: float = get_valid_score("Enter Test 3 score: ")

        average: float = calculate_average(test1, test2, test3)
        grade: str = determine_letter_grade(average)

        student: dict = {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": grade,
        }
        students.append(student)

        print(
            f"Added {student['name']} (ID: {student['id']}) — "
            f"Test 1: {student['test1']:.2f}, Test 2: {student['test2']:.2f}, "
            f"Test 3: {student['test3']:.2f}, Average: {student['average']:.2f}, "
            f"Grade: {student['grade']}"
        )

        again = input("\nAdd another student? (y/n): ").strip().lower()
        if again != "y":
            break


def display_all_students(students: list[dict]) -> None:
    """Display all student records in a formatted table."""
    if not students:
        print("\nNo student records to display.")
        return

    print("\n" + "=" * 92)
    print(
        f"{'Name':<22} {'ID':<12} {'Test 1':>9} {'Test 2':>9} "
        f"{'Test 3':>9} {'Average':>10} {'Grade':>7}"
    )
    print("=" * 92)
    for student in students:
        print(
            f"{student['name']:<22} {student['id']:<12} "
            f"{student['test1']:>9.2f} {student['test2']:>9.2f} {student['test3']:>9.2f} "
            f"{student['average']:>10.2f} {student['grade']:>7}"
        )
    print("=" * 92)


def display_class_statistics(students: list[dict]) -> None:
    """Calculate and display highest average, lowest average, and class average."""
    if not students:
        print("\nNo student records available to compute class statistics.")
        return

    averages = [student["average"] for student in students]
    highest_avg = max(averages)
    lowest_avg = min(averages)
    class_avg = sum(averages) / len(averages)

    top_students = [s for s in students if s["average"] == highest_avg]
    low_students = [s for s in students if s["average"] == lowest_avg]

    top_names = ", ".join(f"{s['name']} ({s['id']})" for s in top_students)
    low_names = ", ".join(f"{s['name']} ({s['id']})" for s in low_students)

    print("\n--- Class Statistics ---")
    print(f"Total Students : {len(students)}")
    print(f"Highest Average: {highest_avg:.2f} ({top_names})")
    print(f"Lowest Average : {lowest_avg:.2f} ({low_names})")
    print(f"Class Average  : {class_avg:.2f}")


def search_student_by_name(students: list[dict]) -> None:
    """Search for students by name using case-insensitive matching."""
    if not students:
        print("\nNo student records available to search.")
        return

    query = get_non_empty_string("\nEnter student name to search: ").lower()
    matches = [student for student in students if query in student["name"].lower()]

    if not matches:
        print(f"No matching student records found for '{query}'.")
        return

    print(f"\nFound {len(matches)} matching record(s):")
    display_all_students(matches)


def save_records(students: list[dict], filename: str = "student_grades.txt") -> None:
    """Save student records to a pipe-delimited file: name|id|test1|test2|test3|average|grade."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                line = (
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
                file.write(line)
        print(f"\nSaved {len(students)} student record(s) to '{filename}'.")
    except OSError as exc:
        print(f"\nError saving to '{filename}': {exc}")


def load_records(filename: str = "student_grades.txt") -> list[dict]:
    """Load student records from 'student_grades.txt' when the program starts."""
    students: list[dict] = []
    if not os.path.exists(filename):
        print(f"No existing '{filename}' found. Starting with an empty record list.")
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, raw_line in enumerate(file, start=1):
                line = raw_line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) < 5:
                    print(f"Skipping malformed line {line_num} in '{filename}'.")
                    continue

                name = parts[0].strip()
                student_id = parts[1].strip()
                test1 = float(parts[2])
                test2 = float(parts[3])
                test3 = float(parts[4])

                average = (
                    float(parts[5])
                    if len(parts) >= 6 and parts[5].strip()
                    else calculate_average(test1, test2, test3)
                )
                grade = (
                    parts[6].strip()
                    if len(parts) >= 7 and parts[6].strip()
                    else determine_letter_grade(average)
                )

                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": grade,
                    }
                )
        print(f"Loaded {len(students)} student record(s) from '{filename}'.")
    except (OSError, ValueError) as exc:
        print(f"Error reading '{filename}': {exc}")

    return students


def read_menu_choice() -> str:
    """Read a menu choice (1-6) or return 'ESC' when Escape is pressed."""
    print("\nEnter choice (1-6) or press ESC to exit: ", end="", flush=True)
    if os.name == "nt":
        import msvcrt

        chars: list[str] = []
        while True:
            ch = msvcrt.getwch()
            if ch == "\x1b":
                print("\nESC pressed.")
                return "ESC"
            elif ch in ("\r", "\n"):
                print()
                return "".join(chars).strip()
            elif ch == "\b":
                if chars:
                    chars.pop()
                    print("\b \b", end="", flush=True)
            else:
                chars.append(ch)
                print(ch, end="", flush=True)
    else:
        import termios
        import tty

        fd = sys.stdin.fileno()
        if not sys.stdin.isatty():
            return input().strip()

        old_settings = termios.tcgetattr(fd)
        chars = []
        try:
            tty.setraw(fd)
            while True:
                ch = sys.stdin.read(1)
                if ch == "\x1b":
                    print("\r\nESC pressed.")
                    return "ESC"
                elif ch in ("\r", "\n"):
                    print()
                    return "".join(chars).strip()
                elif ch in ("\x7f", "\b"):
                    if chars:
                        chars.pop()
                        sys.stdout.write("\b \b")
                        sys.stdout.flush()
                elif ch == "\x03":
                    raise KeyboardInterrupt
                else:
                    chars.append(ch)
                    sys.stdout.write(ch)
                    sys.stdout.flush()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def display_menu() -> None:
    """Display the program menu options."""
    print("\n=== Student Grade Calculator Menu ===")
    print("1. Add new student record(s)")
    print("2. Display all students in a formatted table")
    print("3. Display class statistics")
    print("4. Search for a student by name")
    print("5. Save all student records to 'student_grades.txt'")
    print("6. Reload student records from 'student_grades.txt'")
    print("ESC. Exit program")


def main() -> None:
    filename = "student_grades.txt"
    print("Student Grade Calculator")
    students: list[dict] = load_records(filename)

    while True:
        display_menu()
        choice = read_menu_choice()

        if choice == "ESC":
            print("Exiting Student Grade Calculator. Goodbye!")
            break
        elif choice == "1":
            add_students(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_student_by_name(students)
        elif choice == "5":
            save_records(students, filename)
        elif choice == "6":
            students = load_records(filename)
        else:
            print("Invalid selection. Please choose 1–6 or press ESC to exit.")


if __name__ == "__main__":
    main()