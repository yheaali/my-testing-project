def add(a: int, b: int) -> int:
    return a + b

def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def calculate_discount(price: float, quantity: int) -> float:
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be positive")
    
    if quantity >= 100:
        return 0.30
    elif quantity >= 50:
        return 0.20
    elif quantity >= 10:
        return 0.10
    else:
        return 0.00
