import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from orders import OrderError, cancel_order, order_total  # noqa: E402


def test_total_is_integer_paise():
    items = [{"price_paise": 19950, "quantity": 2}, {"price_paise": 500, "quantity": 1}]
    assert order_total(items) == 40400


def test_total_rejects_empty_order():
    with pytest.raises(OrderError) as error:
        order_total([])
    assert error.value.code == "EMPTY_ORDER"


def test_total_rejects_zero_quantity():
    with pytest.raises(OrderError) as error:
        order_total([{"price_paise": 100, "quantity": 0}])
    assert error.value.code == "BAD_QUANTITY"


def test_cancel_returns_new_order():
    order = {"id": "ORD-1001", "status": "placed"}
    assert cancel_order(order)["status"] == "cancelled"
    assert order["status"] == "placed"


def test_cancel_rejects_shipped_order():
    with pytest.raises(OrderError) as error:
        cancel_order({"id": "ORD-1002", "status": "shipped"})
    assert error.value.code == "ORDER_NOT_CANCELLABLE"
