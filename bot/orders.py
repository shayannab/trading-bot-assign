"""Order placement orchestration."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from typing import Any

from .client import BinanceFuturesClient
from .validators import OrderInput


@dataclass(frozen=True)
class OrderSummary:
    order_id: int | None
    status: str | None
    executed_qty: str | None
    avg_price: str | None
    raw_response: dict[str, Any]


def _format_decimal(value: float) -> str:
    try:
        return format(Decimal(str(value)).normalize(), "f")
    except (InvalidOperation, ValueError):
        return str(value)


def build_order_payload(order: OrderInput) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "symbol": order.symbol,
        "side": order.side,
        "type": order.order_type,
        "quantity": _format_decimal(order.quantity),
    }
    if order.order_type == "LIMIT" and order.price is not None:
        payload["price"] = _format_decimal(order.price)
        payload["timeInForce"] = "GTC"
    return payload


def summarize_order_response(response: dict[str, Any]) -> OrderSummary:
    executed_qty = response.get("executedQty")
    avg_price = response.get("avgPrice")
    if not avg_price and executed_qty:
        try:
            executed = Decimal(str(executed_qty))
            quote = Decimal(str(response.get("cumQuote", "0")))
            if executed > 0:
                avg_price = format((quote / executed).normalize(), "f")
        except (InvalidOperation, ZeroDivisionError, ValueError):
            avg_price = None

    return OrderSummary(
        order_id=response.get("orderId"),
        status=response.get("status"),
        executed_qty=str(executed_qty) if executed_qty is not None else None,
        avg_price=str(avg_price) if avg_price is not None else None,
        raw_response=response,
    )


def place_order(client: BinanceFuturesClient, order: OrderInput) -> tuple[dict[str, Any], OrderSummary]:
    payload = build_order_payload(order)
    response = client.place_futures_order(payload)
    summary = summarize_order_response(response)
    return payload, summary


def to_dict(summary: OrderSummary) -> dict[str, Any]:
    return asdict(summary)
