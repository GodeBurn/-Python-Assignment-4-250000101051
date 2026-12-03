# Q14: Write a function to find the square and cube of a given number.


def square_and_cube(number):
    """Return a tuple containing the square and cube of the number."""
    return number ** 2, number ** 3


def main():
    """Read a number and display its square and cube."""
    try:
        number = float(input("Enter a number: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    square_val, cube_val = square_and_cube(number)
    print(f"Square of {number} = {square_val}")
    print(f"Cube of {number} = {cube_val}")


if __name__ == "__main__":
    main()

