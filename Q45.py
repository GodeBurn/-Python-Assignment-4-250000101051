# Q45: Demonstrate the use of the from module import * statement.

from math import *


def main():
    """Use functions and constants imported via 'from math import *'."""
    try:
        radius = float(input("Enter radius of a sphere: "))
    except ValueError:
        print("Error: Please enter a valid numeric radius.")
        return

    if radius < 0:
        print("Error: Radius cannot be negative.")
        return

    surface_area = 4 * pi * pow(radius, 2)
    print(f"Surface area of sphere = {round(surface_area, 4)}")


if __name__ == "__main__":
    main()

