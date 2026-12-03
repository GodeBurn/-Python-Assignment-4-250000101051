# Q20: Write a function to reverse a given string.


def reverse_string(text):
    """Return the reversed version of the given string."""
    return text[::-1]


def main():
    """Read a string from the user and print its reverse."""
    user_text = input("Enter a string: ")
    if not user_text:
        print("Error: Input string cannot be empty.")
        return

    reversed_text = reverse_string(user_text)
    print(f"Reversed string: {reversed_text}")


if __name__ == "__main__":
    main()

