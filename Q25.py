# Q25: Write a function to find the length of a string without using the len() function.


def find_string_length(text):
    """Count characters in a string manually without calling len()."""
    length = 0
    for _ in text:
        length += 1
    return length


def main():
    """Read a string and display its length."""
    user_text = input("Enter a string: ")
    length = find_string_length(user_text)
    print(f"Length of the string: {length}")


if __name__ == "__main__":
    main()

