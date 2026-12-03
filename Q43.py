# Q43: Import the math module and calculate the square root and factorial of a number.

import math


def main():
    """Read a non-negative integer and compute its square root and factorial."""
    try:
        number = int(input("Enter a non-negative integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    if number < 0:
        print("Error: Number cannot be negative for square root or factorial.")
        return

    root = math.sqrt(number)
    fact = math.factorial(number)
    print(f"Square root of {number} = {round(root, 4)}")
    print(f"Factorial of {number} = {fact}")


if __name__ == "__main__":
    main()

