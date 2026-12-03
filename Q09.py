# Q09: Calculate the value of sine, cosine and tangent for a given angle.

import math


def main():
    """Read an angle in degrees and print its sine, cosine, and tangent."""
    try:
        angle_deg = float(input("Enter an angle in degrees: "))
    except ValueError:
        print("Error: Please enter a valid numeric angle.")
        return

    angle_rad = math.radians(angle_deg)
    sine_val = math.sin(angle_rad)
    cosine_val = math.cos(angle_rad)

    print(f"sin({angle_deg} deg) = {round(sine_val, 6)}")
    print(f"cos({angle_deg} deg) = {round(cosine_val, 6)}")

    if abs(cosine_val) < 1e-12:
        print(f"tan({angle_deg} deg) = Undefined")
    else:
        tangent_val = math.tan(angle_rad)
        print(f"tan({angle_deg} deg) = {round(tangent_val, 6)}")


if __name__ == "__main__":
    main()

