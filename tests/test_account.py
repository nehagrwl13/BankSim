import pytest
from app.models.account import Account, AccountType, AccountStatus

def test_create_savings_account():
    account = Account("ACC101", "Rahul", AccountType.SAVINGS, "5000")
    assert account.balance.amount == 5000
    assert account.status == AccountStatus.ACTIVE
def test_create_current_account():
    account = Account("ACC102", "Aman", AccountType.CURRENT, "500")
    assert account.balance.amount == 500
def test_savings_minimum_balance():
    with pytest.raises(ValueError):
        Account("ACC103", "Neha", AccountType.SAVINGS, "500")
def test_invalid_account_type():
    with pytest.raises(ValueError):
        Account("ACC104", "Riya", "SAVINGS", "5000")
def test_account_is_acive():
    account = Account("ACC105", "Priya", AccountType.SAVINGS, "2000")
    assert account.is_active() is True        
