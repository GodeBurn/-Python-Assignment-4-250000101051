# Q42: Create a module containing functions for addition, subtraction, multiplication and division.

import importlib
import os
import sys
import tempfile

MODULE_CODE = '''"""User-defined arithmetic operations module."""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference a - b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a / b, or None if divisor b is zero."""
    if b == 0:
        return None
    return a / b
'''


def main():
    """Create a temporary arithmetic module, import it, and test all 4 functions."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    with tempfile.TemporaryDirectory() as temp_dir:
        module_path = os.path.join(temp_dir, "arithmetic_module.py")
        with open(module_path, "w", encoding="utf-8") as file_obj:
            file_obj.write(MODULE_CODE)

        sys.path.insert(0, temp_dir)
        try:
            importlib.invalidate_caches()
            import arithmetic_module

            print(f"Addition:       {arithmetic_module.add(num1, num2)}")
            print(f"Subtraction:    {arithmetic_module.subtract(num1, num2)}")
            print(f"Multiplication: {arithmetic_module.multiply(num1, num2)}")
            quotient = arithmetic_module.divide(num1, num2)
            if quotient is None:
                print("Division:       Error (cannot divide by zero)")
            else:
                print(f"Division:       {round(quotient, 4)}")
        finally:
            if temp_dir in sys.path:
                sys.path.remove(temp_dir)
            sys.modules.pop("arithmetic_module", None)


if __name__ == "__main__":
    main()

