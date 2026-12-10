import pytest
from fastapi.testclient import TestClient

from app.main import _ORDERS, app

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_orders() -> None:
    _ORDERS.clear()


def test_create_and_get_order() -> None:
    res = client.post("/orders/ord-1?amount=42.5")
    assert res.status_code == 200
    assert res.json()["status"] == "created"

    fetched = client.get("/orders/ord-1")
    assert fetched.status_code == 200
    assert fetched.json()["amount"] == 42.5


def test_orders_clean_state_repeat() -> None:
    # Repeat shared-state bug to demonstrate Immune Memory instant hit
    from app.main import _ORDERS

    assert len(_ORDERS) == 0, f"Leaked state in _ORDERS: {_ORDERS}"
