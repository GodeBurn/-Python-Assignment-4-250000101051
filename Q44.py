# Q44: Demonstrate importing a specific function from a module.

from math import sqrt


def main():
    try:
        number = float(input("Enter a non-negative number: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    if number < 0:
        print("Error: Cannot compute real square root of a negative number.")
        return

    print(f"Square root of {number} = {round(sqrt(number), 4)}")
main()
