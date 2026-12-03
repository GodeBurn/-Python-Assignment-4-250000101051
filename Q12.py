# Q12: Write a function to add two numbers and display their sum.


def display_sum(num1, num2):
    """Calculate and display the sum of two numbers."""
    total = num1 + num2
    print(f"Sum of {num1} and {num2} is {total}")


def main():
    """Read two numbers and call display_sum()."""
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    display_sum(first, second)


if __name__ == "__main__":
    main()

