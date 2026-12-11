def calculate_total(
    price: float,
    quantity: int,
) -> float:
    """Calculate the total price."""
    if price < 0:
        raise ValueError("Price cannot be negative.")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative.")

    return price * quantity


def format_price(amount: float) -> str:
    """Format a number as a price."""
    return f"Rs. {amount:.2f}"


if __name__ == "__main__":
    total = calculate_total(250.0, 3)
    print(format_price(total))