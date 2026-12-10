"""Minimal Orders API service protected by CIPHER."""

from fastapi import FastAPI

app = FastAPI(title="Orders API")
_ORDERS: dict[str, dict] = {}


@app.post("/orders/{order_id}")
def create_order(order_id: str, amount: float) -> dict:
    _ORDERS[order_id] = {"order_id": order_id, "amount": amount, "status": "created"}
    return _ORDERS[order_id]


@app.get("/orders/{order_id}")
def get_order(order_id: str) -> dict:
    return _ORDERS.get(order_id, {"error": "not_found"})
