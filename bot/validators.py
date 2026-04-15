"""Validation helpers for CLI and order payloads."""

from dataclasses import dataclass


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


class ValidationError(ValueError):
    """Raised when CLI input fails validation."""


@dataclass(frozen=True)
class OrderInput:
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: float | None = None


def validate_order_input(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
) -> OrderInput:
    normalized_symbol = symbol.strip().upper()
    normalized_side = side.strip().upper()
    normalized_order_type = order_type.strip().upper()

    if not normalized_symbol:
        raise ValidationError("Symbol is required.")
    if normalized_side not in VALID_SIDES:
        raise ValidationError(f"Side must be one of {sorted(VALID_SIDES)}.")
    if normalized_order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Order type must be one of {sorted(VALID_ORDER_TYPES)}."
        )
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")

    if normalized_order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValidationError("Price must be greater than 0.")
    elif price is not None:
        raise ValidationError("Price should only be provided for LIMIT orders.")

    return OrderInput(
        symbol=normalized_symbol,
        side=normalized_side,
        order_type=normalized_order_type,
        quantity=quantity,
        price=price,
    )
