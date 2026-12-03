# Q04: Demonstrate type conversion using int(), float() and str().


def main():
    """Read a numeric value and demonstrate int(), float(), and str()."""
    raw_text = input("Enter an integer value (e.g., 25): ").strip()
    if not raw_text:
        print("Error: Input cannot be empty.")
        return

    try:
        int_value = int(raw_text)
        float_value = float(raw_text)
    except ValueError:
        print("Error: Please enter a valid integer string.")
        return

    str_value = str(int_value)

    print(f"Original input: {raw_text!r} -> type: {type(raw_text).__name__}")
    print(f"int() result:   {int_value} -> type: {type(int_value).__name__}")
    print(f"float() result: {float_value} -> type: {type(float_value).__name__}")
    print(f"str() result:   {str_value!r} -> type: {type(str_value).__name__}")


if __name__ == "__main__":
    main()

