import unittest

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from bot.exceptions import ValidationError


class TestValidators(unittest.TestCase):

    def test_valid_symbol(self):
        self.assertIsNone(validate_symbol("BTCUSDT"))

    def test_invalid_symbol(self):
        with self.assertRaises(ValidationError):
            validate_symbol("")

    def test_valid_side(self):
        self.assertIsNone(validate_side("BUY"))
        self.assertIsNone(validate_side("SELL"))

    def test_invalid_side(self):
        with self.assertRaises(ValidationError):
            validate_side("HELLO")

    def test_valid_order_type(self):
        self.assertIsNone(validate_order_type("MARKET"))
        self.assertIsNone(validate_order_type("LIMIT"))

    def test_invalid_order_type(self):
        with self.assertRaises(ValidationError):
            validate_order_type("TEST")

    def test_valid_quantity(self):
        self.assertIsNone(validate_quantity(0.001))

    def test_invalid_quantity(self):
        with self.assertRaises(ValidationError):
            validate_quantity(0)

    def test_limit_requires_price(self):
        with self.assertRaises(ValidationError):
            validate_price("LIMIT", None)

    def test_market_does_not_require_price(self):
        self.assertIsNone(validate_price("MARKET", None))


if __name__ == "__main__":
    unittest.main()