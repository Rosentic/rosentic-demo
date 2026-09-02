def apply_discount(price, pct, code):
    """Return price after a percentage discount, validating a promo code."""
    if not code:
        raise ValueError("promo code required")
    return price * (1 - pct / 100)
