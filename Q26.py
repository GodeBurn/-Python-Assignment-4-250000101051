# Q26: Write a function that accepts two arguments and returns their product.


def multiply_numbers(num1, num2):
    """Return the product of two numbers."""
    return num1 * num2


def main():
    """Read two numbers and print the product returned by multiply_numbers()."""
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    product = multiply_numbers(first, second)
    print(f"Product = {product}")


if __name__ == "__main__":
    main()

