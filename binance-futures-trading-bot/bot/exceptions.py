"""
Custom Exceptions
"""


class ValidationError(Exception):
    """Raised when user input is invalid."""


class OrderPlacementError(Exception):
    """Raised when Binance rejects an order."""