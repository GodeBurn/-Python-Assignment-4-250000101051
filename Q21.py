# Q21: Write a function to calculate the sum of digits of a number.


def sum_of_digits(number):
    """Calculate and return the sum of digits of an integer."""
    remaining = abs(number)
    total = 0
    while remaining > 0:
        total += remaining % 10
        remaining //= 10
    return total


def main():
    """Read an integer and display the sum of its digits."""
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    print(f"Sum of digits of {number} = {sum_of_digits(number)}")


if __name__ == "__main__":
    main()

