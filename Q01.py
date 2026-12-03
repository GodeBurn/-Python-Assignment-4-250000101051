# Q01: Demonstrate the use of abs(), round() and pow() functions.


def main():
    """Prompt for inputs and demonstrate abs(), round(), and pow()."""
    try:
        number = float(input("Enter a decimal number (e.g., -12.3456): "))
        base = float(input("Enter the base for pow(): "))
        exponent = float(input("Enter the exponent for pow(): "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    print(f"abs({number}) = {abs(number)}")

    print(f"round({number}, 2) = {round(number, 2)}")

    print(f"pow({base}, {exponent}) = {pow(base, exponent)}")


if __name__ == "__main__":
    main()

