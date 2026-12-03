# Q28: Write a function to calculate simple interest using arguments and a return statement.


def calculate_simple_interest(principal, rate, time):
    """Calculate and return simple interest: (P * R * T) / 100."""
    return (principal * rate * time) / 100


def main():
    """Read principal, rate, and time, then display the simple interest."""
    try:
        principal = float(input("Enter principal amount: "))
        rate = float(input("Enter annual interest rate (%): "))
        time = float(input("Enter time period (years): "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    if principal < 0 or rate < 0 or time < 0:
        print("Error: Principal, rate, and time cannot be negative.")
        return

    interest = calculate_simple_interest(principal, rate, time)
    print(f"Simple Interest = {round(interest, 2)}")
    print(f"Total Amount = {round(principal + interest, 2)}")


if __name__ == "__main__":
    main()

