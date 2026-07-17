from binance.enums import *
from binance.exceptions import BinanceAPIException


class OrderManager:
    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def place_market_order(self, symbol, side, quantity):
        """
        Place a MARKET order.
        """

        try:
            self.logger.info(
                f"Placing MARKET order | {side} | {symbol} | Qty: {quantity}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )

            self.logger.info(f"Order Success: {order}")

            return order

        except BinanceAPIException as error:
            self.logger.error(error)
            raise

        except Exception as error:
            self.logger.error(error)
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        """
        Place a LIMIT order.
        """

        try:
            self.logger.info(
                f"Placing LIMIT order | {side} | {symbol} | Qty: {quantity} | Price: {price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )

            self.logger.info(f"Order Success: {order}")

            return order

        except BinanceAPIException as error:
            self.logger.error(error)
            raise

        except Exception as error:
            self.logger.error(error)
            raise