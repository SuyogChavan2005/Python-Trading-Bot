import argparse
import sys


def parse_arguments():
    """
    Parse command-line arguments.
    If no arguments are provided, return None
    so the interactive menu can be shown.
    """

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        help="Trading symbol (Example: BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        choices=["BUY", "SELL"],
        help="Order side"
    )

    parser.add_argument(
        "--type",
        choices=["MARKET", "LIMIT"],
        help="Order type"
    )

    parser.add_argument(
        "--quantity",
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Limit order price"
    )

    # No CLI arguments -> Interactive mode
    if len(sys.argv) == 1:
        return None

    args = parser.parse_args()

    # Required arguments when using CLI mode
    required = {
        "symbol": args.symbol,
        "side": args.side,
        "type": args.type,
        "quantity": args.quantity,
    }

    missing = [key for key, value in required.items() if value is None]

    if missing:
        parser.error(
            f"The following arguments are required in CLI mode: {', '.join('--' + m for m in missing)}"
        )

    if args.type == "LIMIT" and args.price is None:
        parser.error("--price is required for LIMIT orders.")

    return args