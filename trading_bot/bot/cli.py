
import argparse
from bot.client import BinanceClient
from bot.orders import create_order
from bot.validators import validate_args
from bot.logging_config import setup_logging

BASE_URL = "https://testnet.binancefuture.com"

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--api-secret", required=True)
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--order-type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    args = parser.parse_args()

    setup_logging()
    validate_args(args)

    client = BinanceClient(args.api_key, args.api_secret, BASE_URL)
    response = create_order(
        client,
        args.symbol,
        args.side,
        args.order_type,
        args.quantity,
        args.price
    )

    print("Order placed successfully")
    print({
        "orderId": response.get("orderId"),
        "status": response.get("status"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice")
    })

if __name__ == "__main__":
    main()
