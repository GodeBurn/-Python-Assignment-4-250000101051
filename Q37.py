# Q37: Demonstrate the use of global variables inside a function.

tax_rate = 0.18


def calculate_total_with_tax(amount):
    """Read the global tax_rate variable to compute total price."""
    tax_amount = amount * tax_rate
    return amount + tax_amount


def main():
    """Read an amount and calculate total using the global tax_rate."""
    try:
        amount = float(input("Enter base amount: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    if amount < 0:
        print("Error: Amount cannot be negative.")
        return

    total = calculate_total_with_tax(amount)
    print(f"Global tax rate: {tax_rate * 100}%")
    print(f"Total amount with tax: {round(total, 2)}")


if __name__ == "__main__":
    main()

