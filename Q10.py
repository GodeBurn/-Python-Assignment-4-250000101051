# Q10: Demonstrate the use of ceil(), floor() and sqrt() functions.

import math


def main():
    """Demonstrate math.ceil(), math.floor(), and math.sqrt() on a number."""
    try:
        number = float(input("Enter a number (e.g., 7.3): "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    print(f"math.ceil({number}) = {math.ceil(number)}")
    print(f"math.floor({number}) = {math.floor(number)}")

    if number < 0:
        print("math.sqrt(): Cannot compute real square root of a negative number.")
    else:
        print(f"math.sqrt({number}) = {round(math.sqrt(number), 4)}")


if __name__ == "__main__":
    main()

