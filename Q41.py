# Q41: Create a user-defined module containing a function to calculate the square of a number and import it into another program.

import importlib
import os
import sys
import tempfile

MODULE_CODE = '''"""User-defined module providing square calculation."""


def square(number):
    """Return the square of the given number."""
    return number ** 2
'''


def main():
    """Create a temporary module, import it, and call its square() function."""
    try:
        number = float(input("Enter a number to square: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    with tempfile.TemporaryDirectory() as temp_dir:
        module_path = os.path.join(temp_dir, "square_module.py")
        with open(module_path, "w", encoding="utf-8") as file_obj:
            file_obj.write(MODULE_CODE)

        sys.path.insert(0, temp_dir)
        try:
            importlib.invalidate_caches()
            import square_module

            result = square_module.square(number)
            print(f"Square of {number} = {result}")
        finally:
            if temp_dir in sys.path:
                sys.path.remove(temp_dir)
            sys.modules.pop("square_module", None)


if __name__ == "__main__":
    main()

