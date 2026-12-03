# Q39: Modify a global variable inside a function using the global keyword.

counter = 0


def increment_counter(step):
    """Modify the global counter variable using the global keyword."""
    global counter
    counter += step


def main():
    """Read an increment value and update the global counter."""
    try:
        step = int(input("Enter step value to add to counter: "))
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    print(f"Initial global counter: {counter}")
    increment_counter(step)
    print(f"Counter after first call: {counter}")
    increment_counter(step)
    print(f"Counter after second call: {counter}")


if __name__ == "__main__":
    main()

