# Q35: Write a function that returns both the sum and product of two numbers.


def sum_and_product(num1, num2):
    """Return both the sum and product of two numbers as a tuple."""
    return num1 + num2, num1 * num2


def main():
    """Read two numbers and unpack the returned sum and product."""
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    total, product = sum_and_product(first, second)
    print(f"Sum = {total}")
    print(f"Product = {product}")


if __name__ == "__main__":
    main()

