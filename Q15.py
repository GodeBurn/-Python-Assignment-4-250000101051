# Q15: Write a function to check whether a number is even or odd.


def check_even_odd(number):
    """Return 'Even' if number is divisible by 2, otherwise 'Odd'."""
    if number % 2 == 0:
        return "Even"
    return "Odd"


def main():
    """Read an integer and display whether it is even or odd."""
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    result = check_even_odd(number)
    print(f"{number} is {result}.")


if __name__ == "__main__":
    main()

