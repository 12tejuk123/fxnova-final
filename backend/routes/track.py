from fastapi import APIRouter, HTTPException, Depends
from models.transaction import Transaction
from datetime import datetime
from pydantic import BaseModel

router = APIRouter(tags=["Track"])

class TrackResponse(BaseModel):
    txn_id: str
    status: str
    risk_flag: str

@router.get("/{txn_id}", response_model=TrackResponse)
async def track_transaction(txn_id: str):
    # Find by txn_id
    txn = await Transaction.find_one(Transaction.txn_id == txn_id)
    if not txn:
         raise HTTPException(status_code=404, detail="Transaction not found")
    
    # Simulate Lifecycle based on time elapsed
    now = datetime.utcnow()
    elapsed = (now - txn.created_at).total_seconds()
    
    status = "processing"
    if elapsed >= 5:
        status = "received"
    elif elapsed >= 2.5:
         status = "sent"
         
    return {
        "txn_id": txn.txn_id,
        "status": status,
        "risk_flag": txn.risk_flag
    }
