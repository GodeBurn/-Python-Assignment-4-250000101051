# Q33: Write a function that accepts a list as an argument and returns its largest element.


def get_largest_element(items):
    """Return the largest element from a non-empty list, or None if empty."""
    if not items:
        return None
    largest = items[0]
    for element in items[1:]:
        if element > largest:
            largest = element
    return largest


def main():
    """Read a list of numbers and print the largest element returned."""
    raw_input = input("Enter numbers separated by spaces: ").strip()
    if not raw_input:
        print("Error: The list is empty.")
        return

    try:
        numbers = [float(item) for item in raw_input.split()]
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    largest = get_largest_element(numbers)
    print(f"Largest element in {numbers} is {largest}")


if __name__ == "__main__":
    main()

