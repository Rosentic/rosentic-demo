from payment.discount import apply_discount


def checkout_total(price):
    """Apply the standard five percent checkout discount."""
    return apply_discount(price, 5)
