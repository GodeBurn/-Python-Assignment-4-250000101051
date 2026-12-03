# Q22: Write a function to find the largest element in a list.


def find_largest(numbers):
    """Return the largest number in a non-empty list using a loop."""
    largest = numbers[0]
    for item in numbers[1:]:
        if item > largest:
            largest = item
    return largest


def main():
    """Read a list of numbers and display its largest element."""
    raw_input = input("Enter numbers separated by spaces: ").strip()
    if not raw_input:
        print("Error: List cannot be empty.")
        return

    try:
        numbers = [float(item) for item in raw_input.split()]
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    largest_value = find_largest(numbers)
    print(f"Largest element: {largest_value}")


if __name__ == "__main__":
    main()

