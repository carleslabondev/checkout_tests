import requests
import pytest
from db_helper import query
import os
from dotenv import load_dotenv

load_dotenv()
API_BASE = os.getenv("API_BASE_URL")

def test_successful_payment():
    payload = {
        "userId": 1,
        "items": [{"itemId": 101, "quantity": 2}],
        "payment": {
            "cardNumber": "4111111111111111",
            "expiryDate": "12/30",
            "cvv": "123",
            "cardHolderName": "John Doe"
        },
        "totalAmount": 100
    }

    response = requests.post(f"{API_BASE}/checkout", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "orderId" in data

    order_id = data["orderId"]
    sales_hdr = query("SELECT * FROM sales_hdr WHERE sales_id=%s", [order_id])
    assert sales_hdr[0]["payment_status"] == "PAID"

    sales_lin = query("SELECT * FROM sales_lin WHERE sales_id=%s", [order_id])
    assert len(sales_lin) == len(payload["items"])

def test_declined_payment():
    payload = {
        "userId": 2,
        "items": [{"itemId": 102, "quantity": 1}],
        "payment": {
            "cardNumber": "1234567890123456",
            "expiryDate": "12/30",
            "cvv": "123",
            "cardHolderName": "Jane Doe"
        },
        "totalAmount": 50
    }

    response = requests.post(f"{API_BASE}/checkout", json=payload)
    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False

    sales_hdr = query(
        "SELECT * FROM sales_hdr WHERE user_id=%s ORDER BY created_at DESC LIMIT 1",
        [payload["userId"]]
    )
    if sales_hdr:
        assert sales_hdr[0]["payment_status"] != "PAID"