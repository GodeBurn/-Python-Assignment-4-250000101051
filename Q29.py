# Q29: Write a function to demonstrate positional arguments.


def describe_student(name, age, course):
    """Display student details using positional parameter order."""
    print(f"Name: {name}, Age: {age}, Course: {course}")


def main():
    """Demonstrate how argument order matters with positional arguments."""
    name = input("Enter student name: ").strip() or "Riya"
    try:
        age = int(input("Enter student age: "))
    except ValueError:
        print("Error: Age must be a valid integer.")
        return

    if age <= 0:
        print("Error: Age must be positive.")
        return

    course = input("Enter course name: ").strip() or "Python"

    print("Calling with positional arguments:")
    describe_student(name, age, course)


if __name__ == "__main__":
    main()

