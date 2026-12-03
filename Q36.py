# Q36: Demonstrate the use of local variables inside a function.


def calculate_discount(price):
    """Demonstrate local variables that exist only inside this function."""
    discount_rate = 0.10
    discount_amount = price * discount_rate
    final_price = price - discount_amount
    print(f"Inside function -> Discount: {discount_amount}, Final: {final_price}")
    return final_price


def main():
    """Read a price and show local variable usage inside a function."""
    try:
        price = float(input("Enter item price: "))
    except ValueError:
        print("Error: Please enter a valid numeric price.")
        return

    if price < 0:
        print("Error: Price cannot be negative.")
        return

    payable = calculate_discount(price)
    print(f"Outside function -> Payable amount: {payable}")


if __name__ == "__main__":
    main()

