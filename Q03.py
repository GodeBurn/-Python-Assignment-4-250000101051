# Q03: Calculate the sum of elements in a list using sum().


def main():
    """Read numbers into a list and compute their sum using sum()."""
    raw_input = input("Enter numbers separated by spaces: ").strip()
    if not raw_input:
        print("Error: Please enter at least one number.")
        return

    try:
        numbers = [float(item) for item in raw_input.split()]
    except ValueError:
        print("Error: Please enter valid numeric values only.")
        return

    total = sum(numbers)
    print(f"List: {numbers}")
    print(f"Sum of elements: {total}")


if __name__ == "__main__":
    main()

