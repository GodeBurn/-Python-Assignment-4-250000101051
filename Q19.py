# Q19: Write a function to check whether a string is a palindrome.


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards."""
    cleaned = text.lower()
    return cleaned == cleaned[::-1]


def main():
    """Read a string and check if it is a palindrome."""
    user_text = input("Enter a string: ").strip()
    if not user_text:
        print("Error: Input string cannot be empty.")
        return

    if is_palindrome(user_text):
        print(f"{user_text!r} is a palindrome.")
    else:
        print(f"{user_text!r} is not a palindrome.")


if __name__ == "__main__":
    main()

