from datetime import datetime
from app.models.money import Money
from app.models.account import AccountStatus, AccountType
from app.models.transaction import Transaction
from decimal import Decimal
from app.models.statement import Statement
from app.database.transaction_repository import TransactionRepository
from app.database.schema import create_tables

class TransactionService:
    def __init__(self):
        self.transactions= []
        self.transaction_repository= TransactionRepository()
        create_tables()

    def deposit(self,account,amount):
        if account.status != AccountStatus.ACTIVE:
            raise ValueError("Account is not active")
        money = Money(amount)
        if money.amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")
        account.balance = account.balance + money
        transaction= Transaction(
            account.account_id, "DEPOSIT", money.amount
        )
        self.transactions.append(transaction)
        self.transaction_repository.save(transaction)

    def withdraw(self,account,amount):
        if account.status != AccountStatus.ACTIVE:
            raise ValueError("Account is not Active")
        money = Money(amount)
        if money.amount <=0:
            raise ValueError("Withdrawal amount must be greater than zero")
        today= datetime.now().date()
        today_withdrawals= sum(
            transaction.amount.amount
            for transaction in self.transactions
            if transaction.account_id== account.account_id
            and transaction.transaction_type=="WITHDRAWAL"
            and transaction.timestamp.date()== today
        )    
        if today_withdrawals + money.amount > Decimal("50000"):
            raise ValueError("Daily withdrawal limit of Rs. 50,000 exceeded")
        if account.account_type ==AccountType.SAVINGS:
            remaining_balance = account.balance.amount - money.amount
            if remaining_balance < 1000:
                raise ValueError("Savings account must maintain minimum blance of Rs. 1000")
        account.balance = account.balance - money
        transaction= Transaction(
            account.account_id, "WITHDRAWAL", money.amount
        )
        self.transactions.append(transaction)
        self.transaction_repository.save(transaction)          
    
    def transfer(self, sender, receiver, amount):
        if sender.account_id== receiver.account_id:
            raise ValueError("Cannot transfer to the same account")
        if sender.status!= AccountStatus.ACTIVE:
            raise ValueError("Sender account is not active")
        if receiver.status!= AccountStatus.ACTIVE:
            raise ValueError("Receiver account is not active")
        money= Money(amount)
        if money.amount <= 0:
            raise ValueError("Transfer amount must be greater than zero")
        if sender.account_type== AccountType.SAVINGS:
            remaining_balance= sender.balance.amount - money.amount
            if remaining_balance< 1000:
                raise ValueError("Savings account must maintain minimum balance of Rs. 1000")
        sender_old_balance= sender.balance
        receiver_old_balance= receiver.balance
        transaction_count= len(self.transactions)
        try:
            sender.balance= sender.balance- money
            receiver.balance= receiver.balance + money
            out_transaction= Transaction(
                sender.account_id, "TRANSFER_OUT", money.amount
            )
            in_transaction= Transaction(
                receiver.account_id, "TRANSFER_IN", money.amount
            )
            self.transactions.append(out_transaction)
            self.transactions.append(in_transaction)
            self.transaction_repository.save_many(
                [out_transaction, in_transaction]
            )


        except Exception:
            sender.balance= sender_old_balance
            receiver.balance= receiver_old_balance
            del self.transactions[transaction_count:]
            raise
        return True    

        
    
    def freeze_account(self, account):
        if account.status== AccountStatus.CLOSED:
            raise ValueError("Cannot freeze a closed account")
        account.status= AccountStatus.FROZEN
        return True    
    
    def unfreeze_account(self, account):
        if account.status== AccountStatus.CLOSED:
            raise ValueError("Cannot unfreeze a closed account")
        account.status= AccountStatus.ACTIVE
        return True 

    def close_account(self, account):
        if account.balance.amount!= 0:
            raise ValueError("Cannot close account with non-zero balance")
        if account.status== AccountStatus.CLOSED:
            raise ValueError("Account is already closed")
        account.status= AccountStatus.CLOSED
        return True

    def get_statement(self, account, start_date, end_date):
        account_transactions= [
            transaction
            for transaction in self.transactions
            if transaction.account_id== account.account_id
        ]
        statement= Statement(account.account_id, account_transactions)
        return statement.get_transactions(start_date, end_date)