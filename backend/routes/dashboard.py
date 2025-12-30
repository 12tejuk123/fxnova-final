from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from middleware.auth_middleware import get_current_user
from models.user import User
from models.transaction import Transaction

router = APIRouter(tags=["Dashboard"])

class DashboardResponse(BaseModel):
    email: str
    kyc_status: str
    last_transaction_status: Optional[str] = None

@router.get("/", response_model=DashboardResponse)
async def get_dashboard(email: str = Depends(get_current_user)):
    # Fetch User
    user = await User.find_one(User.email == email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Fetch Last Transaction
    last_tx = await Transaction.find(
        Transaction.user_email == email
    ).sort("-created_at").first_or_none()
    
    status = last_tx.status if last_tx else None

    return {
        "email": user.email,
        "kyc_status": user.kyc_status,
        "last_transaction_status": status
    }
