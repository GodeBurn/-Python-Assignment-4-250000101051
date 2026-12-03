# Q17: Write a function to calculate the factorial of a number.


def calculate_factorial(number):
    """Calculate the factorial of a non-negative integer using a loop."""
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result


def main():
    """Read a non-negative integer and display its factorial."""
    try:
        number = int(input("Enter a non-negative integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    if number < 0:
        print("Error: Factorial is not defined for negative numbers.")
        return

    print(f"Factorial of {number} = {calculate_factorial(number)}")


if __name__ == "__main__":
    main()

