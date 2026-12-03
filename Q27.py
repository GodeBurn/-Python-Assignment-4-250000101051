# Q27: Write a function that accepts three numbers and returns the greatest number.


def greatest_of_three(a, b, c):
    """Return the greatest value among three numbers."""
    greatest = a
    if b > greatest:
        greatest = b
    if c > greatest:
        greatest = c
    return greatest


def main():
    """Read three numbers and display the greatest value."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        num3 = float(input("Enter third number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    result = greatest_of_three(num1, num2, num3)
    print(f"Greatest number: {result}")


if __name__ == "__main__":
    main()

