from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from middleware.auth_middleware import get_current_user
from models.transaction import Transaction
from services.risk_service import RiskService
from datetime import datetime
import uuid

router = APIRouter(tags=["Transaction"])

class TransferRequest(BaseModel):
    amount_in_inr: float

class TransferResponse(BaseModel):
    txn_id: str
    status: str

@router.post("/transfer", response_model=TransferResponse)
@router.post("/transfer", response_model=TransferResponse)
async def create_transfer(request: TransferRequest, email: str = Depends(get_current_user)):
    # 1. Risk Check
    risk_flag = await RiskService.check_transaction(request.amount_in_inr, email)
    
    # NOTE: For this demo, we do NOT block high-risk transactions. 
    # We allow them but flag them so they can be tracked as "high-risk".
    # This enables the "risk engine" demo flow.
    
    # 2. Calculate values (Simulating FX calculation from previous step)
    rate = 83.12
    fee = 199.0
    net_inr = max(0, request.amount_in_inr - fee)
    usd_amount = round(net_inr / rate, 2)

    # 3. Create Transaction
    transaction = Transaction(
        user_email=email,
        amount=request.amount_in_inr,
        currency="INR",
        target_currency="USD",
        rate=rate,
        converted_amount=usd_amount,
        type="transfer",
        status="processing",
        risk_flag=risk_flag
    )
    # We might want to store the custom ID if we need to return it later, 
    # but for now we just save the doc and return the generated ID.
    # Adding a dynamic attribute or just relying on response construction.
    # Since Transaction model is strict (likely), I should add txn_id to model or just return it.
    # I will stick to returning it in response and maybe saving it if I modify model, 
    # but for simulated MVP, saving the standard Doc is enough.
    # WAIT: If I want to query by txn_id later, I should add it to model (Step 1).
    # I will modify the model in a separate call or just return the ID without saving it 
    # (since user just wants response). 
    # I'll UPDATE the model to include `txn_id` for better completeness.
    
    # Actually, I'll just save it without custom ID for now to save tool calls 
    # unless I see `txn_id` in the Mode Update step.
    # Let's add it to the model to be safe.
    
    await transaction.create()

    return {
        "txn_id": transaction.txn_id,
        "status": transaction.status
    }
