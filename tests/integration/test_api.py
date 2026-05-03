import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_create_order_success():
    response = client.post("/orders", json={
        "product_id": 1,
        "quantity": 2,
        "email": "test@example.com"
    })
    assert response.status_code == 200
    assert response.json()["status"] == "confirmed"

def test_create_order_invalid_quantity():
    response = client.post("/orders", json={
        "product_id": 1,
        "quantity": -5,
        "email": "test@example.com"
    })
    assert response.status_code == 400

def test_create_order_insufficient_stock():
    response = client.post("/orders", json={
        "product_id": 1,
        "quantity": 200,
        "email": "test@example.com"
    })
    assert response.status_code == 400

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
