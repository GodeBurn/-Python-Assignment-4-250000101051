# Q50: Create a simple user-defined package containing two modules and import functions from both modules.

from Q50package.basic_ops import add, multiply
from Q50package.advanced_ops import power, square_root


def main():

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    print(f"add({num1}, {num2}) = {add(num1, num2)}")
    print(f"multiply({num1}, {num2}) = {multiply(num1, num2)}")
    print(f"power({num1}, {num2}) = {power(num1, num2)}")
    root = square_root(num1)
    if root is None:
        print(f"square_root({num1}) = Error (negative number)")
    else:
        print(f"square_root({num1}) = {round(root, 4)}")


main()
