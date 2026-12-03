# Q49: Create a user-defined module for student marks calculation and use it in another Python program.

import Q49module

def main():
    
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

    total = Q49module.calculate_total(marks)
    percentage = Q49module.calculate_percentage(marks)
    grade = Q49module.determine_grade(percentage)

    print(f"Student:    {student_name}")
    print(f"Total:      {total} / {len(marks) * 100}")
    print(f"Percentage: {round(percentage, 2)}%")
    print(f"Grade:      {grade}")


main()
