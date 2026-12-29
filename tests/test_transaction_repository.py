from app.models.transaction import Transaction
from app.database.transaction_repository import TransactionRepository
from app.database.schema import create_tables

def test_save_and_get_transaction():
    import uuid
    account_id= f"ACC_{uuid.uuid4().hex[:8]}"
    transaction= Transaction(
        account_id,
        "DEPOSIT",
        "2000"
    )
    repository= TransactionRepository()
    repository.save(transaction)
    saved_transactions= repository.get_by_account_id(account_id)
    assert len(saved_transactions)== 1
    assert saved_transactions[0]["account_id"]== account_id
    assert saved_transactions[0]["transaction_type"]== "DEPOSIT"
    assert saved_transactions[0]["amount"]== 2000.0
