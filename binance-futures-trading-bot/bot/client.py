"""
Binance Client Wrapper

Creates a reusable Binance Futures Testnet client.
"""

from binance.client import Client

from bot.config import API_KEY, API_SECRET, BASE_URL


def get_client() -> Client:
    """
    Create and return a configured Binance Futures Testnet client.
    """

    client = Client(
        api_key=API_KEY,
        api_secret=API_SECRET,
    )

    # Binance Futures Testnet URL
    client.FUTURES_URL = f"{BASE_URL}/fapi"

    return client


client = get_client()