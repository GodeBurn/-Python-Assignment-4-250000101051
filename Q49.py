# Q49: Create a user-defined module for student marks calculation and use it in another Python program.

import importlib
import os
import sys
import tempfile

MARKS_MODULE_CODE = '''"""Module for calculating student total marks, percentage, and grade."""


def calculate_total(marks):
    """Return the sum of marks."""
    return sum(marks)


def calculate_percentage(marks, max_per_subject=100):
    """Return the percentage scored across all subjects."""
    if not marks or max_per_subject <= 0:
        return 0.0
    return (sum(marks) / (len(marks) * max_per_subject)) * 100


def determine_grade(percentage):
    """Return a letter grade based on the percentage."""
    if percentage >= 90:
        return "A+"
    if percentage >= 75:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 40:
        return "C"
    return "F"
'''


def main():
    """Create a temporary student marks module and compute a report."""
    student_name = input("Enter student name: ").strip() or "Student"
    raw_marks = input("Enter marks out of 100 separated by spaces: ").strip()
    if not raw_marks:
        print("Error: Marks list cannot be empty.")
        return

    try:
        marks = [float(item) for item in raw_marks.split()]
    except ValueError:
        print("Error: All marks must be numeric values.")
        return

    if any(mark < 0 or mark > 100 for mark in marks):
        print("Error: Marks must be between 0 and 100.")
        return

    with tempfile.TemporaryDirectory() as temp_dir:
        module_path = os.path.join(temp_dir, "student_marks.py")
        with open(module_path, "w", encoding="utf-8") as file_obj:
            file_obj.write(MARKS_MODULE_CODE)

        sys.path.insert(0, temp_dir)
        try:
            importlib.invalidate_caches()
            import student_marks

            total = student_marks.calculate_total(marks)
            percentage = student_marks.calculate_percentage(marks)
            grade = student_marks.determine_grade(percentage)

            print(f"Student:    {student_name}")
            print(f"Total:      {total} / {len(marks) * 100}")
            print(f"Percentage: {round(percentage, 2)}%")
            print(f"Grade:      {grade}")
        finally:
            if temp_dir in sys.path:
                sys.path.remove(temp_dir)
            sys.modules.pop("student_marks", None)


if __name__ == "__main__":
    main()

