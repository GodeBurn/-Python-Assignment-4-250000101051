# Q40: Demonstrate how local variables behave when two different functions use variables with the same name.


def function_one():
    """Define a local variable named 'value' in function_one."""
    value = 100
    print(f"Inside function_one, value = {value}")


def function_two():
    """Define an independent local variable named 'value' in function_two."""
    value = 250
    print(f"Inside function_two, value = {value}")


def main():
    """Call both functions and show their local variables stay isolated."""
    function_one()
    function_two()
    function_one()


if __name__ == "__main__":
    main()

