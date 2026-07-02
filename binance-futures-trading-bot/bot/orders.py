"""
Order Placement Module

Handles MARKET and LIMIT order placement on Binance Futures Testnet.
"""

from requests.exceptions import RequestException
from binance.exceptions import BinanceAPIException

from bot.client import client
from bot.logging_config import logger
from bot.exceptions import OrderPlacementError


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
):
    """
    Place a MARKET or LIMIT order on Binance Futures Testnet.

    Args:
        symbol (str): Trading pair (e.g. BTCUSDT)
        side (str): BUY or SELL
        order_type (str): MARKET or LIMIT
        quantity (float): Order quantity
        price (float, optional): Required for LIMIT orders

    Returns:
        dict: Binance API response

    Raises:
        OrderPlacementError: If order placement fails.
    """

    order = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        order["price"] = price
        order["timeInForce"] = "GTC"

    logger.info(
        "Order Request | "
        f"Symbol={symbol.upper()} | "
        f"Side={side.upper()} | "
        f"Type={order_type.upper()} | "
        f"Quantity={quantity} | "
        f"Price={price if price else 'MARKET'}"
    )

    try:

        response = client.futures_create_order(**order)

        logger.info(
            "Order Placed | "
            f"OrderID={response.get('orderId')} | "
            f"Status={response.get('status')} | "
            f"ExecutedQty={response.get('executedQty')} | "
            f"AvgPrice={response.get('avgPrice', 'N/A')}"
        )

        return response

    except BinanceAPIException as error:

        logger.error(
            f"Binance API Error | {error}"
        )

        raise OrderPlacementError(
            f"Binance API Error: {error}"
        )

    except RequestException as error:

        logger.error(
            f"Network Error | {error}"
        )

        raise OrderPlacementError(
            "Network connection failed."
        )

    except Exception as error:

        logger.exception(
            "Unexpected Error"
        )

        raise OrderPlacementError(
            str(error)
        )