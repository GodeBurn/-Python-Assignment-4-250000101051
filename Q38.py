# Q38: Demonstrate the difference between local and global variables having the same name.

message = "I am the GLOBAL message"


def show_local_scope():
    """Create a local variable with the same name without altering global."""
    message = "I am the LOCAL message"
    print(f"Inside function:  {message}")


def main():
    """Compare global and local variables sharing the same identifier."""
    print(f"Before function:  {message}")
    show_local_scope()
    print(f"After function:   {message}")


if __name__ == "__main__":
    main()

