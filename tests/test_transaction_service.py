import pytest
from app.models.account import AccountType, Account
from app.services.transaction_service import TransactionService
from app.models.account import AccountType, Account, AccountStatus

def test_deposit():
    account = Account("ACC101", "Rahul", AccountType.SAVINGS, "5000")
    service = TransactionService()
    service.deposit(account, "1000")
    assert account.balance.amount == 6000

def test_withdrawal():
    account = Account("ACC102", "Aman", AccountType.SAVINGS, "5000")
    service = TransactionService()
    service.withdraw(account, "1000")
    assert account.balance.amount == 4000

def test_zero_deposit_rejected():
    account = Account("ACC103", "Riya", AccountType.SAVINGS, "5000")
    service = TransactionService()
    with pytest.raises(ValueError):
        service.deposit(account, "0")

def test_negative_withdrawal_rejected():
    account = Account("ACC104", "Neha", AccountType.SAVINGS, "5000")
    service = TransactionService()
    with pytest.raises(ValueError):
        service.withdraw(account, "-500")

def test_savings_minimum_balance():
    account = Account("ACC105", "Priyaa", AccountType.SAVINGS, "2000")
    service = TransactionService()
    with pytest.raises(ValueError):
        service.withdraw(account, "1500")

def test_deposit_transaction_is_recorded():
    account= Account("ACC106", "Riya", AccountType.SAVINGS, "5000")
    service= TransactionService()
    service.deposit(account, "1000")
    assert len(service.transactions)== 1
    assert service.transactions[0].transaction_type== "DEPOSIT"
    assert service.transactions[0].amount.amount== 1000

def test_withdrawal_transaction_is_recorded():
    account= Account("ACC107", "Aman", AccountType.SAVINGS, "5000")
    service= TransactionService()
    service.withdraw(account, "1000")
    assert len(service.transactions)== 1
    assert service.transactions[0].transaction_type== "WITHDRAWAL"
    assert service.transactions[0].amount.amount== 1000  

def test_daily_withdrawal_limit():
    account= Account("ACC108", "Rahul", AccountType.CURRENT, "100000")
    service= TransactionService()
    service.withdraw(account, "30000")
    with pytest.raises(ValueError):
        service.withdraw(account, "25000")
    assert account.balance.amount== 70000          

def test_successful_transfer():
    sender= Account("ACC201", "Rahul", AccountType.CURRENT, "50000")
    receiver= Account("ACC202", "Aman", AccountType.CURRENT, "10000")
    service= TransactionService()
    service.transfer(sender, receiver, "5000")
    assert sender.balance.amount== 45000
    assert receiver.balance.amount== 15000

def test_transfer_to_same_account():
    account= Account("ACC203", "Riya", AccountType.CURRENT, "20000")
    service= TransactionService()
    with pytest.raises(ValueError):
        service.transfer(account, account, "1000")

def test_transfer_to_frozen_account():
    sender= Account("ACC204", "Neha", AccountType.CURRENT, "20000")
    receiver= Account("ACC205", "Priya", AccountType.CURRENT, "10000")
    receiver.status= AccountStatus.FROZEN   
    service= TransactionService()
    with pytest.raises(ValueError):
        service.transfer(sender, receiver, "1000")

def test_transfer_records_transactions():
    sender= Account("ACC206", "Rahul", AccountType.CURRENT, "20000")
    receiver= Account("ACC207", "Aman", AccountType.CURRENT, "10000")   
    service= TransactionService()
    service.transfer(sender, receiver, "2000")
    assert len(service.transactions)== 2
    assert service.transactions[0].transaction_type== "TRANSFER_OUT"
    assert service.transactions[1].transaction_type== "TRANSFER_IN"
    
def test_freeze_account():
    account= Account("ACC301", "Rahul", AccountType.CURRENT, "10000")
    service= TransactionService()
    service.freeze_account(account)
    assert account.status== AccountStatus.FROZEN

def test_unfreeze_account():
    account= Account("ACC302", "Aman", AccountType.CURRENT, "10000")
    service= TransactionService()
    service.freeze_account(account)
    service.unfreeze_account(account)
    assert account.status== AccountStatus.ACTIVE

def test_cannot_freeze_closed_account():
    account= Account("ACC303", "Riya", AccountType.CURRENT, "10000")
    service= TransactionService()
    account.status= AccountStatus.CLOSED
    with pytest.raises(ValueError):
        service.freeze_account(account)

def test_close_account_with_zero_balance():
    account= Account("ACC401", "Rahul", AccountType.CURRENT, "0")
    service= TransactionService()
    service.close_account(account)
    assert account.status== AccountStatus.CLOSED

def test_cannot_close_account_with_nonzero_balance():
    account= Account("ACC402", "Aman", AccountType.CURRENT, "1000")
    service= TransactionService()
    with pytest.raises(ValueError):
        service.close_account(account)

def test_cannot_close_already_closed_account():
    account= Account("ACC403", "Riya", AccountType.CURRENT, "0")
    service= TransactionService()
    account.status= AccountStatus.CLOSED
    with pytest.raises(ValueError):
        service.close_account(account)

def test_get_statement():
    from datetime import date
    account= Account("ACC501", "Rahul", AccountType.CURRENT, "10000")
    service= TransactionService()
    service.deposit(account, "2000")
    service.withdraw(account, "1000")
    result= service.get_statement(
        account,
        date.today(),
        date.today()
    )
    assert len(result)== 2
    assert result[0].transaction_type== "DEPOSIT"
    assert result[1].transaction_type== "WITHDRAWAL"

def test_transfer_rollback_on_failure(monkeypatch):
    sender= Account("ACC601", "Rahul", AccountType.CURRENT, "20000")
    receiver= Account("Acc602", "Aman", AccountType.CURRENT, "10000")
    service= TransactionService()
    sender_balance= sender.balance
    receiver_balance= receiver.balance
    def fail_transaction(*args, **kwargs):
        raise ValueError("Simulated failure")
    monkeypatch.setattr(
        "app.services.transaction_service.Transaction",
        fail_transaction
    )
    with pytest.raises(ValueError):
        service.transfer(sender, receiver, "5000")
    assert sender.balance== sender_balance
    assert receiver.balance== receiver_balance
    assert len(service.transactions)== 0        