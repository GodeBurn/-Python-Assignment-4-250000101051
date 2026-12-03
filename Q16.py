# Q16: Write a function to find the greatest among three numbers.


def find_greatest(num1, num2, num3):
    """Compare three numbers and return the greatest one."""
    if num1 >= num2 and num1 >= num3:
        return num1
    if num2 >= num1 and num2 >= num3:
        return num2
    return num3


def main():
    """Read three numbers and display the greatest among them."""
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
        third = float(input("Enter third number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    greatest = find_greatest(first, second, third)
    print(f"The greatest number is {greatest}")


if __name__ == "__main__":
    main()

