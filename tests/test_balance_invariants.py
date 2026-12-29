from app.models.account import Account, AccountType
from app.services.transaction_service import TransactionService

def test_depposit_increases_balance_correctly():
    account= Account("ACC701", "Rahul", AccountType.CURRENT, "10000")
    service= TransactionService()
    service.deposit(account, "2000")
    assert account.balance.amount== 12000

def test_withdrawal_decreases_balance_correctly():
    account= Account("ACC702", "Aman", AccountType.CURRENT, "10000")
    service= TransactionService()
    service.withdraw(account, "3000")
    assert account.balance.amount== 7000

def test_transfer_preserves_total_balance():
    sender= Account("ACC703", "Riya", AccountType.CURRENT, "20000")
    receiver= Account("ACC704", "Neha", AccountType.CURRENT, "10000")
    service= TransactionService()
    total_before= sender.balance.amount + receiver.balance.amount
    service.transfer(sender, receiver, "5000")
    total_after= sender.balance.amount + receiver.balance.amount
    assert total_before== total_after
