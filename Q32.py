# Q32: Write a function to demonstrate variable-length arguments using *args.


def sum_all(*args):
    """Accept any number of numeric arguments and return their total."""
    total = 0
    for value in args:
        total += value
    return total


def main():
    """Demonstrate *args with fixed calls and user-provided numbers."""
    print(f"sum_all(10, 20) = {sum_all(10, 20)}")
    print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")

    raw_input = input("Enter numbers separated by spaces: ").strip()
    if not raw_input:
        print("sum_all() with no numbers = 0")
        return

    try:
        numbers = [float(item) for item in raw_input.split()]
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    print(f"Sum of entered numbers = {sum_all(*numbers)}")


if __name__ == "__main__":
    main()

