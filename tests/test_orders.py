from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_and_get_order() -> None:
    res = client.post("/orders/ord-1?amount=42.5")
    assert res.status_code == 200
    assert res.json()["status"] == "created"

    fetched = client.get("/orders/ord-1")
    assert fetched.status_code == 200
    assert fetched.json()["amount"] == 42.5
