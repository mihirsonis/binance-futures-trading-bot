"""
CLI Entry Point for Binance Futures Trading Bot
"""

import argparse
import sys

from bot.orders import place_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from bot.logging_config import logger
from bot.exceptions import ValidationError, OrderPlacementError


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (Example: BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order Side"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order Type"
    )

    parser.add_argument(
        "--qty",
        required=True,
        type=float,
        help="Order Quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Required only for LIMIT order"
    )

    args = parser.parse_args()

    try:

        validate_symbol(args.symbol)
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.qty)
        validate_price(args.type, args.price)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol      : {args.symbol.upper()}")
        print(f"Side        : {args.side}")
        print(f"Order Type  : {args.type}")
        print(f"Quantity    : {args.qty}")

        if args.type == "LIMIT":
            print(f"Price       : {args.price}")

        response = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.qty,
            price=args.price,
        )

        avg_price = response.get("avgPrice")

        if not avg_price or avg_price == "0.00000":
            avg_price = "N/A"

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID      : {response.get('orderId')}")
        print(f"Status        : {response.get('status')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Average Price : {avg_price}")

        print("\n===================================")
        print("✅ Order Placed Successfully")
        print("===================================")

    except ValidationError as error:

        logger.error(error)

        print("\n❌ Validation Error")
        print(error)
        sys.exit(1)

    except OrderPlacementError as error:

        logger.error(error)

        print("\n❌ Order Placement Failed")
        print(error)
        sys.exit(1)

    except Exception as error:

        logger.exception("Unexpected Error")

        print("\n❌ Unexpected Error")
        print(error)
        sys.exit(1)


if __name__ == "__main__":
    main()