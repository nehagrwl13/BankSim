from enum import Enum
from app.models.money import Money
class AccountType(Enum):
    SAVINGS = "SAVINGS"
    CURRENT = "CURRENT"
class AccountStatus(Enum):
    ACTIVE = "ACTIVE"
    FROZEN = "FROZEN"
    CLOSED = "CLOSED"
class Account:
    def __init__(self, account_id, customer_name, account_type, initial_balance):
        self.account_id = account_id
        self.customer_name = customer_name
        self.account_type = account_type
        self.status = AccountStatus.ACTIVE
        self.balance = Money(initial_balance)

        if not isinstance(account_type, AccountType):
            raise ValueError("Invalid account type")
        if account_type == AccountType.SAVINGS:
            if self.balance.amount < 1000:
                raise ValueError("Savings account requires a minimum balance of Rs. 1000")
    def get_balance(self):
        return self.balance
    def is_active(self):
        return self.status == AccountStatus.ACTIVE                



