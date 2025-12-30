from beanie import Document
from pydantic import Field
from datetime import datetime
import uuid

class Transaction(Document):
    txn_id: str = Field(default_factory=lambda: f"TXN{uuid.uuid4().hex[:8].upper()}")
    user_email: str
    amount: float
    currency: str
    target_currency: str
    rate: float
    converted_amount: float
    type: str  # 'conversion', 'transfer'
    status: str = "completed"
    risk_flag: str = "normal"
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "transactions"
