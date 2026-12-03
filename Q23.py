# Q23: Write a function to calculate the average of a list of numbers.


def calculate_average(numbers):
    """Calculate and return the arithmetic mean of a non-empty list."""
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def main():
    """Read numbers into a list and display their average."""
    raw_input = input("Enter numbers separated by spaces: ").strip()
    if not raw_input:
        print("Error: Cannot calculate the average of an empty list.")
        return

    try:
        numbers = [float(item) for item in raw_input.split()]
    except ValueError:
        print("Error: Please enter valid numbers only.")
        return

    average = calculate_average(numbers)
    print(f"Average = {round(average, 2)}")


if __name__ == "__main__":
    main()

