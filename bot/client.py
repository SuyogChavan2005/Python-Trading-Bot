import os

from dotenv import load_dotenv
from binance.client import Client


load_dotenv()


class BinanceClient:

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")

    def get_client(self):

        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API credentials not found in .env file"
            )

        client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )

        return client