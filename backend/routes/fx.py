from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["FX"])

class QuoteResponse(BaseModel):
    amount_in_inr: float
    fx_rate: float
    fee: float
    amount_in_usd: float
    delivery_time: str

@router.get("/quote", response_model=QuoteResponse)
async def get_quote(amount: float):
    # Simulated Logic
    # 1. Static Rate
    fx_rate = 83.12
    
    # 2. Simple Fee
    fee = 199.00
    
    # 3. Calculation
    # amount_in_usd = (amount - fee) / rate
    net_amount = amount - fee
    if net_amount < 0:
        net_amount = 0
    
    amount_in_usd = round(net_amount / fx_rate, 2)
    
    return {
        "amount_in_inr": amount,
        "fx_rate": fx_rate,
        "fee": fee,
        "amount_in_usd": amount_in_usd,
        "delivery_time": "5 minutes"
    }

@router.get("/rates")
async def get_rates():
    # Keeping existing endpoint for reference, though it's now at /api/rates
    return {"USD_EUR": 0.92, "USD_INR": 83.12}
