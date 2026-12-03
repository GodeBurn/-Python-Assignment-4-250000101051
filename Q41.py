# Q41: Create a user-defined module containing a function to calculate the square of a number and import it into another program.

import square_module


def main():
    try:
        number = float(input("Enter a number to square: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    result = square_module.square(number)
    print(f"Square of {number} = {result}")

main()
