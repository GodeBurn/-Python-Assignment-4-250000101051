# Q42: Create a module containing functions for addition, subtraction, multiplication and division.
import Q42arithmeticmodule

def main():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    print(f"Addition: {arithmetic_module.add(num1, num2)}")
    print(f"Subtraction: {arithmetic_module.subtract(num1, num2)}")
    print(f"Multiplication: {arithmetic_module.multiply(num1, num2)}")

    quotient = arithmetic_module.divide(num1, num2)
    if quotient is None:
        print("Division: Error (cannot divide by zero)")
    else:
        print(f"Division: {round(quotient, 4)}")
main()
