"""Order rules. Money is integer paise."""
from __future__ import annotations

STATUSES = ("placed", "shipped", "delivered", "cancelled")


class OrderError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def order_total(items: list[dict]) -> int:
    """Return the total of all items in paise."""
    if not items:
        raise OrderError("EMPTY_ORDER", "Add at least one item to the order.")
    for item in items:
        if item["quantity"] < 1:
            raise OrderError("BAD_QUANTITY", "Set quantity to 1 or more.")
    return sum(item["price_paise"] * item["quantity"] for item in items)


def cancel_order(order: dict) -> dict:
    """Return a cancelled copy of an order that has not shipped."""
    if order["status"] != "placed":
        raise OrderError(
            "ORDER_NOT_CANCELLABLE",
            f"Order is {order['status']}. Only a placed order can be cancelled.",
        )
    return {**order, "status": "cancelled"}
