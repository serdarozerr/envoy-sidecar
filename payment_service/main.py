from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4

app = FastAPI(title="Payment Service")


class PaymentReqeust(BaseModel):
    order_id:str
    amount: float

@app.post("/payments/charge")
def charge(request: PaymentReqeust):
    return {
        "payment_id": str(uuid4()),
        "order_id":request.order_id,
        "amount":request.amount,
        "status": "PAID",
        "service":"payment-service" 
    }
