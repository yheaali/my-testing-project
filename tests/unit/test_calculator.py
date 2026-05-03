import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.calculator import add, divide, calculate_discount

def test_add_positive_numbers():
    assert add(2, 3) == 5

def test_add_negative_numbers():
    assert add(-2, -3) == -5

def test_add_zero():
    assert add(5, 0) == 5

def test_divide_normal():
    assert divide(10, 2) == 5.0

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_no_discount_under_10():
    assert calculate_discount(100, 5) == 0.00

def test_10_percent_discount():
    assert calculate_discount(100, 10) == 0.10

def test_20_percent_discount():
    assert calculate_discount(100, 50) == 0.20

def test_30_percent_discount():
    assert calculate_discount(100, 100) == 0.30

def test_negative_price():
    with pytest.raises(ValueError):
        calculate_discount(-100, 5)

@pytest.mark.parametrize("quantity,expected", [
    (5, 0.00),
    (10, 0.10),
    (50, 0.20),
    (100, 0.30),
])
def test_discount_tiers(quantity, expected):
    assert calculate_discount(100, quantity) == expected
