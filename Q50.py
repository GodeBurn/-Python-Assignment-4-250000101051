# Q50: Create a simple user-defined package containing two modules and import functions from both modules.

import importlib
import os
import sys
import tempfile

BASIC_OPS_CODE = '''"""Basic arithmetic functions inside the package."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b
'''

ADVANCED_OPS_CODE = '''"""Advanced math functions inside the package."""

import math


def power(base, exp):
    """Return base raised to exp."""
    return base ** exp


def square_root(number):
    """Return square root for non-negative numbers, else None."""
    if number < 0:
        return None
    return math.sqrt(number)
'''


def main():
    """Create a temporary package with two modules and import from both."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    with tempfile.TemporaryDirectory() as temp_dir:
        pkg_dir = os.path.join(temp_dir, "my_math_pkg")
        os.makedirs(pkg_dir)

        with open(os.path.join(pkg_dir, "__init__.py"), "w", encoding="utf-8") as f:
            f.write('"""Simple user-defined math package."""\n')
        with open(os.path.join(pkg_dir, "basic_ops.py"), "w", encoding="utf-8") as f:
            f.write(BASIC_OPS_CODE)
        with open(os.path.join(pkg_dir, "advanced_ops.py"), "w", encoding="utf-8") as f:
            f.write(ADVANCED_OPS_CODE)

        sys.path.insert(0, temp_dir)
        try:
            importlib.invalidate_caches()
            from my_math_pkg.basic_ops import add, multiply
            from my_math_pkg.advanced_ops import power, square_root

            print(f"add({num1}, {num2}) = {add(num1, num2)}")
            print(f"multiply({num1}, {num2}) = {multiply(num1, num2)}")
            print(f"power({num1}, {num2}) = {power(num1, num2)}")
            root = square_root(num1)
            if root is None:
                print(f"square_root({num1}) = Error (negative number)")
            else:
                print(f"square_root({num1}) = {round(root, 4)}")
        finally:
            if temp_dir in sys.path:
                sys.path.remove(temp_dir)
            for mod_name in (
                "my_math_pkg.basic_ops",
                "my_math_pkg.advanced_ops",
                "my_math_pkg",
            ):
                sys.modules.pop(mod_name, None)


if __name__ == "__main__":
    main()

