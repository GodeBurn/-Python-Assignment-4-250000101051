# Q18: Write a function to check whether a number is prime.


def is_prime(number):
    """Return True if number is prime, otherwise False."""
    if number <= 1:
        return False
    limit = int(number ** 0.5) + 1
    for divisor in range(2, limit):
        if number % divisor == 0:
            return False
    return True


def main():
    """Read an integer and print whether it is a prime number."""
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    if is_prime(number):
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")


if __name__ == "__main__":
    main()

