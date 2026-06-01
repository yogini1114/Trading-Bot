import argparse
import os
from dotenv import dotenv_values

from bot.client import BinanceClient
from bot.orders import place_order, print_order_summary, print_order_response
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

logger = setup_logger()


def get_credentials():
    # try loading from .env file first
    config = dotenv_values(".env")
    api_key = config.get("API_KEY") or os.environ.get("BINANCE_API_KEY")
    api_secret = config.get("API_SECRET") or os.environ.get("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("API credentials not found in .env file.")
        api_key = input("Enter your Binance Testnet API Key: ").strip()
        api_secret = input("Enter your Binance Testnet API Secret: ").strip()

    return api_key, api_secret


def main():
    parser = argparse.ArgumentParser(
        description="Simple Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol",     type=str, required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side",       type=str, required=True, help="BUY or SELL")
    parser.add_argument("--type",       type=str, required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity",   type=float, required=True, help="Order quantity")
    parser.add_argument("--price",      type=float, required=False, help="Limit price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        symbol, side, order_type, quantity, price = validate_inputs(
            args.symbol, args.side, args.order_type, args.quantity, args.price
        )
    except ValueError as e:
        print(f"\n[Validation Error]\n{e}\n")
        logger.error(f"Validation failed: {e}")
        return

    print_order_summary(symbol, side, order_type, quantity, price)

    api_key, api_secret = get_credentials()
    client = BinanceClient(api_key, api_secret)

    try:
        response = place_order(client, symbol, side, order_type, quantity, price)
        print_order_response(response)
        print("[SUCCESS] Order placed successfully!")
        logger.info("Order completed successfully")

    except Exception as e:
        print(f"\n[FAILED] Could not place order: {e}\n")
        logger.error(f"Order failed: {e}")


if __name__ == "__main__":
    main()
