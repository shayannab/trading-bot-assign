"""CLI entry point for Binance Futures testnet order placement."""

from __future__ import annotations

import argparse
import json
import sys

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import BinanceClientError, BinanceFuturesClient
from bot.logging_config import setup_logging
from bot.orders import place_order
from bot.validators import ValidationError, validate_order_input


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Place MARKET or LIMIT orders on Binance Futures Testnet (USDT-M)."
    )
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument(
        "--order-type",
        required=True,
        dest="order_type",
        help="Order type: MARKET or LIMIT",
    )
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    logger = setup_logging()

    try:
        order = validate_order_input(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
        client = BinanceFuturesClient(logger=logger)
        payload, summary = place_order(client=client, order=order)

        print("\nOrder Request Summary")
        print(json.dumps(payload, indent=2))
        print("\nOrder Response Details")
        print(
            json.dumps(
                {
                    "orderId": summary.order_id,
                    "status": summary.status,
                    "executedQty": summary.executed_qty,
                    "avgPrice": summary.avg_price,
                },
                indent=2,
            )
        )
        print("\nSUCCESS: Order placed on Binance Futures Testnet.")
        return 0

    except ValidationError as exc:
        logger.error("validation_error: %s", exc)
        print(f"FAILURE: Invalid input - {exc}")
        return 2
    except BinanceClientError as exc:
        logger.error("client_setup_error: %s", exc)
        print(f"FAILURE: Client setup error - {exc}")
        return 3
    except BinanceAPIException as exc:
        logger.exception("binance_api_error")
        print(f"FAILURE: Binance API error - {exc}")
        return 4
    except BinanceRequestException as exc:
        logger.exception("binance_request_error")
        print(f"FAILURE: Network/request error - {exc}")
        return 5
    except Exception as exc:  # pragma: no cover
        logger.exception("unexpected_error")
        print(f"FAILURE: Unexpected error - {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
