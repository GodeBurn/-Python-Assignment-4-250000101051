# Q24: Write a function to count vowels in a given string.


def count_vowels(text):
    """Count and return the number of vowels in the given string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


def main():
    """Read a string and print its vowel count."""
    user_text = input("Enter a string: ")
    if not user_text:
        print("Vowel count: 0")
        return

    total_vowels = count_vowels(user_text)
    print(f"Number of vowels: {total_vowels}")


if __name__ == "__main__":
    main()

