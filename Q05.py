# Q05: Demonstrate the use of bin(), oct() and hex() functions.


def main():
    """Convert an integer to binary, octal, and hexadecimal representations."""
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    print(f"Decimal:     {number}")
    print(f"Binary:      {bin(number)}")
    print(f"Octal:       {oct(number)}")
    print(f"Hexadecimal: {hex(number)}")


if __name__ == "__main__":
    main()

