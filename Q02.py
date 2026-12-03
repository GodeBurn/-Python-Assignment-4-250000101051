# Q02: Find the maximum and minimum values from a given collection using built-in functions.


def main():
    """Read a collection of numbers and print its maximum and minimum."""
    raw_input = input("Enter numbers separated by spaces: ").strip()
    if not raw_input:
        print("Error: The collection cannot be empty.")
        return

    try:
        numbers = [float(item) for item in raw_input.split()]
    except ValueError:
        print("Error: All items must be valid numbers.")
        return

    maximum_value = max(numbers)
    minimum_value = min(numbers)

    print(f"Numbers: {numbers}")
    print(f"Maximum value: {maximum_value}")
    print(f"Minimum value: {minimum_value}")


if __name__ == "__main__":
    main()

