from bot.client import BinanceClient
from bot.cli import parse_arguments
from bot.logging_config import setup_logger
from bot.orders import OrderManager

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def interactive_menu():
    """Interactive CLI menu (Bonus Feature)."""

    print("\n======================================")
    print(" Binance Futures Trading Bot")
    print("======================================")
    print("1. Place Market Order")
    print("2. Place Limit Order")
    print("3. Exit")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":

        symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper().strip()
        side = input("Enter Side (BUY/SELL): ").upper().strip()
        quantity = float(input("Enter Quantity: "))

        return {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity,
            "price": None,
        }

    elif choice == "2":

        symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper().strip()
        side = input("Enter Side (BUY/SELL): ").upper().strip()
        quantity = float(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        return {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
        }

    elif choice == "3":
        print("Goodbye!")
        return None

    else:
        raise ValueError("Invalid menu option.")


def main():

    logger = setup_logger()

    try:

        logger.info("Starting Binance Futures Trading Bot")

        # --------------------------------------------------
        # CLI or Interactive Mode
        # --------------------------------------------------

        args = parse_arguments()

        if args is None:

            data = interactive_menu()

            if data is None:
                return

            symbol = data["symbol"]
            side = data["side"]
            order_type = data["type"]
            quantity = data["quantity"]
            price = data["price"]

        else:

            symbol = args.symbol
            side = args.side
            order_type = args.type
            quantity = args.quantity
            price = args.price

        # --------------------------------------------------
        # Validation
        # --------------------------------------------------

        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)

        if order_type == "LIMIT":
            price = validate_price(price)

        # --------------------------------------------------
        # Order Summary
        # --------------------------------------------------

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {quantity}")

        if price is not None:
            print(f"Price      : {price}")

        print("===================================")

        confirm = input("\nConfirm Order? (Y/N): ").strip().upper()

        if confirm != "Y":
            print("\nOrder Cancelled.")
            return

        # --------------------------------------------------
        # Connect to Binance
        # --------------------------------------------------

        logger.info("Connecting to Binance Futures Testnet...")

        client = BinanceClient().get_client()

        logger.info("Connected Successfully")

        order_manager = OrderManager(client, logger)

        # --------------------------------------------------
        # Place Order
        # --------------------------------------------------

        if order_type == "MARKET":

            response = order_manager.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
            )

        else:

            response = order_manager.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price,
            )

        if not response:
            raise Exception("No response received from Binance.")

        # --------------------------------------------------
        # Display Response
        # --------------------------------------------------

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID       : {response.get('orderId', 'N/A')}")
        print(f"Status         : {response.get('status', 'N/A')}")
        print(f"Executed Qty   : {response.get('executedQty', 'N/A')}")
        print(f"Average Price  : {response.get('avgPrice', 'N/A')}")
        print("====================================")

        logger.info(f"Order Response: {response}")

        print("\n✅ Order placed successfully.")

    except KeyboardInterrupt:

        print("\nProgram cancelled by user.")

    except Exception as error:

        logger.exception(error)
        print(f"\n❌ Error: {error}")


if __name__ == "__main__":
    main()