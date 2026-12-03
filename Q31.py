# Q31: Write a function to demonstrate default arguments.


def greet_user(name, greeting="Hello"):
    """Display a greeting using a default value if greeting is omitted."""
    print(f"{greeting}, {name}!")


def main():
    """Demonstrate calling a function with and without the default argument."""
    name = input("Enter your name: ").strip() or "Ananya"
    custom_greeting = input(
        "Enter a custom greeting (leave blank for default): "
    ).strip()

    print("Using default argument:")
    greet_user(name)

    if custom_greeting:
        print("Using provided argument:")
        greet_user(name, custom_greeting)


if __name__ == "__main__":
    main()

