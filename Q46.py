# Q46: Demonstrate importing a module using an alias.

import math as m


def main():
    """Use the alias 'm' to access functions from the math module."""
    try:
        base = float(input("Enter a positive number for logarithm: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    if base <= 0:
        print("Error: Logarithm is defined only for positive numbers.")
        return

    print(f"m.log10({base}) = {round(m.log10(base), 4)}")
    print(f"m.pi = {round(m.pi, 4)}")


if __name__ == "__main__":
    main()

