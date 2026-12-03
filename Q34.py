# Q34: Write a function that accepts a string and returns the number of uppercase and lowercase characters.


def count_case_characters(text):
    """Return a tuple (uppercase_count, lowercase_count) for the string."""
    upper_count = 0
    lower_count = 0
    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
    return upper_count, lower_count


def main():
    """Read a string and print its uppercase and lowercase letter counts."""
    user_text = input("Enter a string: ")
    if not user_text:
        print("Uppercase letters: 0")
        print("Lowercase letters: 0")
        return

    upper_total, lower_total = count_case_characters(user_text)
    print(f"Uppercase letters: {upper_total}")
    print(f"Lowercase letters: {lower_total}")


if __name__ == "__main__":
    main()

