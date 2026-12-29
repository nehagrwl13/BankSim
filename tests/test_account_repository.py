from app.models.account import Account, AccountType
from app.database.account_repository import AccountRepository
from app.database.schema import create_tables

def test_save_and_get_account():
    create_tables()
    account= Account(
        "ACC801",
        "Rahul",
        AccountType.CURRENT,
        "10000"
    )
    repository= AccountRepository()
    repository.save(account)
    saved_account= repository.get_by_id("ACC801")
    assert saved_account is not None
    assert saved_account["account_id"]== "ACC801"
    assert saved_account["account_holder"]== "Rahul"
    assert saved_account["balance"]== 10000.0