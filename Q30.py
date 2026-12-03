# Q30: Write a function to demonstrate keyword arguments.


def book_ticket(passenger_name, destination, seat_class):
    """Display ticket booking summary."""
    print(
        f"Ticket booked for {passenger_name} to {destination} "
        f"({seat_class} class)."
    )


def main():
    """Demonstrate calling a function using keyword arguments out of order."""
    name = input("Enter passenger name: ").strip() or "Karan"
    city = input("Enter destination city: ").strip() or "Delhi"
    seat = input("Enter seat class: ").strip() or "Economy"

    book_ticket(seat_class=seat, passenger_name=name, destination=city)


if __name__ == "__main__":
    main()

