from models.transaction import Transaction
from datetime import datetime, timedelta

class RiskService:
    @staticmethod
    async def check_transaction(amount: float, user_email: str) -> str:
        # Rule 1: Amount > 5,00,000 -> high-risk
        if amount > 500000:
            return "high-risk"
            
        # Rule 2: More than 2 transfers/day -> suspicious
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        daily_count = await Transaction.find(
            Transaction.user_email == user_email,
            Transaction.created_at >= today_start
        ).count()
        
        if daily_count >= 2:
            return "suspicious"
            
        # Rule 3: Repeated same amount -> suspicious
        last_txn = await Transaction.find(
            Transaction.user_email == user_email
        ).sort("-created_at").first_or_none()
        
        if last_txn and last_txn.amount == amount:
             return "suspicious"
             
        # Rule 4: Else -> normal
        return "normal"
