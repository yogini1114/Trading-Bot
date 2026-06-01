def validate_inputs(symbol, side, order_type, quantity, price=None):
    errors = []

    if not symbol or not isinstance(symbol, str):
        errors.append("Symbol cannot be empty")
    else:
        symbol = symbol.upper().strip()

    side = side.upper().strip() if side else ""
    if side not in ("BUY", "SELL"):
        errors.append("Side must be BUY or SELL")

    order_type = order_type.upper().strip() if order_type else ""
    if order_type not in ("MARKET", "LIMIT"):
        errors.append("Order type must be MARKET or LIMIT")

    try:
        quantity = float(quantity)
        if quantity <= 0:
            errors.append("Quantity must be greater than 0")
    except (TypeError, ValueError):
        errors.append("Quantity must be a valid number")

    if order_type == "LIMIT":
        if price is None:
            errors.append("Price is required for LIMIT orders")
        else:
            try:
                price = float(price)
                if price <= 0:
                    errors.append("Price must be greater than 0")
            except (TypeError, ValueError):
                errors.append("Price must be a valid number")

    if errors:
        raise ValueError("\n".join(errors))

    return symbol, side, order_type, quantity, price
