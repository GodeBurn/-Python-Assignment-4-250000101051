# Q11: Write a user-defined function to display a welcome message.


def display_welcome(name):
    """Display a friendly welcome message for the given name."""
    print(f"Welcome, {name}! Have a great time learning Python.")


def main():
    """Prompt for a name and call the welcome message function."""
    user_name = input("Enter your name: ").strip()
    if not user_name:
        user_name = "Guest"
    display_welcome(user_name)


if __name__ == "__main__":
    main()

