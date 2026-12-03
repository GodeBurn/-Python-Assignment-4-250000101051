# Q41: Create a user-defined module containing a function to calculate the square of a number and import it into another program.

import Q41module
def main():
    try:
        number = float(input("Enter a number to square: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    result = Q41module.square(number)
    print(f"Square of {number} = {result}")

main()
