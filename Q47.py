# Q47: Use the random module to generate five random integers.

import random


def main():
    """Generate and print five random integers within a user-given range."""
    try:
        low = int(input("Enter lower bound (integer): "))
        high = int(input("Enter upper bound (integer): "))
    except ValueError:
        print("Error: Please enter valid integers.")
        return

    if low > high:
        print("Error: Lower bound cannot be greater than upper bound.")
        return

    random_numbers = [random.randint(low, high) for _ in range(5)]
    print(f"Five random integers between {low} and {high}: {random_numbers}")


if __name__ == "__main__":
    main()

