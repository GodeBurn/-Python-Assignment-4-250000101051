# Q48: Use the math module to calculate the value of a mathematical expression.

import math


def main():
    """Evaluate sqrt(a^2 + b^2) + sin(radians(angle)) using the math module."""
    try:
        a = float(input("Enter value of a: "))
        b = float(input("Enter value of b: "))
        angle = float(input("Enter angle in degrees: "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    hypotenuse = math.sqrt(math.pow(a, 2) + math.pow(b, 2))
    result = hypotenuse + math.sin(math.radians(angle))
    print(f"Result of sqrt(a^2 + b^2) + sin(angle) = {round(result, 4)}")


if __name__ == "__main__":
    main()

