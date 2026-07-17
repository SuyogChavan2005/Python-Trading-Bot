VALID_ORDER_TYPES = ["MARKET", "LIMIT"]
VALID_SIDES = ["BUY", "SELL"]


def validate_symbol(symbol):
    """
    Validate trading symbol.
    """

    symbol = symbol.upper()

    if len(symbol) < 6:
        raise ValueError("Invalid trading symbol.")

    return symbol


def validate_side(side):
    """
    Validate order side.
    """

    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")

    return side


def validate_order_type(order_type):
    """
    Validate order type.
    """

    order_type = order_type.upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")

    return order_type


def validate_quantity(quantity):
    """
    Validate order quantity.
    """

    try:
        quantity = float(quantity)

        if quantity <= 0:
            raise ValueError

        return quantity

    except ValueError:
        raise ValueError("Quantity must be greater than 0.")


def validate_price(price):
    """
    Validate limit price.
    """

    try:
        price = float(price)

        if price <= 0:
            raise ValueError

        return price

    except ValueError:
        raise ValueError("Price must be greater than 0.")
    