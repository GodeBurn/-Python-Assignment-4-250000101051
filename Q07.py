# Q07: Calculate the factorial of a number using the math module.

import math


def main():
    """Compute the factorial of a non-negative integer using math.factorial()."""
    try:
        number = int(input("Enter a non-negative integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    if number < 0:
        print("Error: Factorial is not defined for negative numbers.")
        return

    result = math.factorial(number)
    print(f"Factorial of {number} is {result}")


if __name__ == "__main__":
    main()

