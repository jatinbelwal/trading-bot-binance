import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price required for LIMIT order"
    )

    args = parser.parse_args()

    try:

        validate_side(args.side)
        validate_order_type(args.type)

        # LIMIT order validation
        if args.type == "LIMIT" and not args.price:
            raise ValueError("Price is required for LIMIT order")

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol      : {args.symbol}")
        print(f"Side        : {args.side}")
        print(f"Type        : {args.type}")
        print(f"Quantity    : {args.quantity}")
        print(f"Price       : {args.price}")

        response = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID       : {response.get('orderId')}")
        print(f"Status         : {response.get('status')}")
        print(f"Executed Qty   : {response.get('executedQty')}")
        print(f"Avg Price      : {response.get('avgPrice')}")

        print("\nSUCCESS: Order placed successfully!")

    except Exception as e:

        print(f"\nERROR: {str(e)}")


if __name__ == "__main__":
    main()