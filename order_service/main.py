from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import os
from uuid import uuid4

app=FastAPI(title="Order Service")
PAYMENT_PROXY_URL=os.getenv("PAYMET_PROXY_URL","http://127.0.0.1:15001/payments/charge")

class OrderRequest(BaseModel):
    item_id:str
    quantity:int
    unit_price:float

@app.post("/orders")
async def create_order(request:OrderRequest):
    order_id=str(uuid4())
    amount= request.quantity * request.unit_price

    payment_load={
        "order_id":order_id,
        "amount":amount
    }

    async with httpx.AsyncClient(timeout=3.0) as client:
        payment_response= await client.post(PAYMENT_PROXY_URL, json=payment_load)
        payment_response.raise_for_status()

    return {
        "order_id": order_id,
        "item_id": request.item_id,
        "quantity": request.quantity,
        "amount": amount,
        "order_status": "CREATED",
        "payment": payment_response.json(),
        "service": "order-service",
    }