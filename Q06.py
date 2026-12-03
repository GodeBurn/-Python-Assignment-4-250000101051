# Q06: Calculate the square root of a number using the math module.

import math


def main():
    """Compute the square root of a non-negative number using math.sqrt()."""
    try:
        number = float(input("Enter a non-negative number: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    if number < 0:
        print("Error: Cannot calculate the real square root of a negative number.")
        return

    result = math.sqrt(number)
    print(f"Square root of {number} is {result}")


if __name__ == "__main__":
    main()

