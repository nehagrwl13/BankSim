from datetime import datetime
from uuid import uuid4
from app.models.money import Money

class Transaction:
    """Stores details of a banking transaction"""
    def __init__(self, account_id, transaction_type, amount):
        self.transaction_id= str(uuid4())
        self.account_id= account_id
        self.transaction_type= transaction_type
        self.amount= Money(amount)
        self.timestamp= datetime.now()

    def get_details(self):
        return {
            "transaction_id": self.transaction_id,
            "account_id": self.account_id,
            "transaction_type": self.transaction_type,
            "amount": str(self.amount),
            "timestamp": self.timestamp.isoformat()
        }    
