# Q13: Write a function to calculate the area of a circle.

import math


def calculate_circle_area(radius):
    """Return the area of a circle for a given non-negative radius."""
    return math.pi * (radius ** 2)


def main():
    """Read the radius and print the computed circle area."""
    try:
        radius = float(input("Enter the radius of the circle: "))
    except ValueError:
        print("Error: Please enter a valid numeric radius.")
        return

    if radius < 0:
        print("Error: Radius cannot be negative.")
        return

    area = calculate_circle_area(radius)
    print(f"Area of the circle = {round(area, 4)}")


if __name__ == "__main__":
    main()

