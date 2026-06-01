from bot.logging_config import setup_logger

logger = setup_logger()


def place_order(client, symbol, side, order_type, quantity, price=None):
    logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}" +
                (f" at price {price}" if price else ""))

    result = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    logger.info(f"Order placed successfully. ID: {result.get('orderId')}, Status: {result.get('status')}")
    return result


def print_order_summary(symbol, side, order_type, quantity, price=None):
    print("\n--- Order Request ---")
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("--------------------")


def print_order_response(response):
    print("\n--- Order Response ---")
    print(f"  Order ID   : {response.get('orderId', 'N/A')}")
    print(f"  Symbol     : {response.get('symbol', 'N/A')}")
    print(f"  Status     : {response.get('status', 'N/A')}")
    print(f"  Side       : {response.get('side', 'N/A')}")
    print(f"  Type       : {response.get('type', 'N/A')}")
    print(f"  Executed   : {response.get('executedQty', '0')}")
    avg_price = response.get('avgPrice') or response.get('price', 'N/A')
    print(f"  Avg Price  : {avg_price}")
    print("----------------------\n")
