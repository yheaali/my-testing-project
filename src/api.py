from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class OrderRequest(BaseModel):
    product_id: int
    quantity: int
    email: str

@app.post("/orders")
def create_order(order: OrderRequest):
    if order.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")
    if order.quantity > 100:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    return {
        "status": "confirmed",
        "order_id": 12345,
        "total_price": order.quantity * 100
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}
