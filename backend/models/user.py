from beanie import Document
from pydantic import EmailStr, Field
from datetime import datetime
from typing import Optional

class User(Document):
    email: EmailStr = Field(unique=True)
    full_name: str
    hashed_password: str
    balance: float = 10000.0  # Simulated initial balance
    currency: str = "USD"
    kyc_status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "users"
