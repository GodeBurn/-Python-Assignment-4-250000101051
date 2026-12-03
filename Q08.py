# Q08: Calculate the GCD and LCM of two numbers using mathematical functions.

import math


def main():
    """Compute the GCD and LCM of two integers using math.gcd and math.lcm."""
    try:
        num1 = int(input("Enter the first integer: "))
        num2 = int(input("Enter the second integer: "))
    except ValueError:
        print("Error: Please enter valid integers.")
        return

    gcd_value = math.gcd(num1, num2)
    lcm_value = math.lcm(num1, num2)

    print(f"GCD of {num1} and {num2} = {gcd_value}")
    print(f"LCM of {num1} and {num2} = {lcm_value}")


if __name__ == "__main__":
    main()

