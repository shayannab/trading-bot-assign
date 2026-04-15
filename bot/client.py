"""Binance Futures Testnet API wrapper."""

import logging
import os
from typing import Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException


class BinanceClientError(RuntimeError):
    """Raised for local client setup errors."""


class BinanceFuturesClient:
    """Thin wrapper around python-binance futures endpoints."""

    def __init__(self, logger: logging.Logger) -> None:
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        if not api_key or not api_secret:
            raise BinanceClientError(
                "Missing API credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET."
            )

        self.logger = logger
        self.client = Client(api_key=api_key, api_secret=api_secret, testnet=True)
        # Force USDT-M futures testnet base URL.
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def place_futures_order(self, payload: dict[str, Any]) -> dict[str, Any]:
        self.logger.info("api_request futures_create_order payload=%s", payload)
        try:
            response = self.client.futures_create_order(**payload)
            self.logger.info("api_response futures_create_order response=%s", response)
            return response
        except (BinanceAPIException, BinanceRequestException):
            self.logger.exception("api_error futures_create_order payload=%s", payload)
            raise
