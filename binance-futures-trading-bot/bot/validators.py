"""
Input Validation Module
"""

from bot.exceptions import ValidationError


def validate_symbol(symbol: str):

    if len(symbol.strip()) == 0:
        raise ValidationError("Symbol cannot be empty.")


def validate_side(side: str):

    if side.upper() not in ("BUY", "SELL"):
        raise ValidationError("Side must be BUY or SELL.")


def validate_order_type(order_type: str):

    if order_type.upper() not in ("MARKET", "LIMIT"):
        raise ValidationError(
            "Order Type must be MARKET or LIMIT."
        )


def validate_quantity(quantity: float):

    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than zero."
        )


def validate_price(order_type, price):

    if order_type.upper() == "LIMIT":

        if price is None:

            raise ValidationError(
                "LIMIT order requires price."
            )

        if price <= 0:

            raise ValidationError(
                "Price must be greater than zero."
            )